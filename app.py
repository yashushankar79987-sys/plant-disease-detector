import base64
import io
import os

import cv2
import numpy as np
from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from PIL import Image, ImageOps, UnidentifiedImageError

from diseases import CROP_DISEASES

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STATIC_DIR = os.path.join(BASE_DIR, "static")

app = FastAPI(title="Kisan Leaf Doctor", version="2.0.0")

if os.path.isdir(STATIC_DIR):
    app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


def _prepare_rgb_image(pil_image):
    """Normalize EXIF orientation and composite transparent channels onto white."""
    transposed = ImageOps.exif_transpose(pil_image)
    if transposed.mode in ("RGBA", "LA") or (
        transposed.mode == "P" and "transparency" in transposed.info
    ):
        rgba = transposed.convert("RGBA")
        background = Image.new("RGBA", rgba.size, (255, 255, 255, 255))
        return Image.alpha_composite(background, rgba).convert("RGB")
    return transposed.convert("RGB")


def _extract_valid_spots(mask, min_spot_area=60):
    """Return morphological-opened mask and filtered contours above min_spot_area."""
    cleaned = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    contours, _ = cv2.findContours(cleaned, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    valid = [c for c in contours if cv2.contourArea(c) >= min_spot_area]
    return cleaned, valid


def extract_and_analyze_spots(pil_image, crop_name="General / Other Crop"):
    """Segment the leaf, measure color ratios/spots, and classify crop health."""
    img_rgb = np.array(_prepare_rgb_image(pil_image))
    img_rgb = cv2.resize(img_rgb, (400, 400))
    hsv = cv2.cvtColor(img_rgb, cv2.COLOR_RGB2HSV)

    # --- Step A: Isolate the leaf anchored to actual plant foliage ---
    # Start from green/yellow-green plant hues (20..92) so skin, wood, soil, and
    # non-plant objects are not mistaken for a leaf.
    sat_mask = cv2.inRange(hsv[:, :, 1], 45, 255)
    val_mask = cv2.inRange(hsv[:, :, 2], 25, 255)
    plant_hue_mask = cv2.inRange(hsv[:, :, 0], 20, 92)
    foliage_mask = cv2.bitwise_and(cv2.bitwise_and(sat_mask, val_mask), plant_hue_mask)

    kernel = np.ones((7, 7), np.uint8)
    foliage_mask = cv2.morphologyEx(foliage_mask, cv2.MORPH_CLOSE, kernel)
    foliage_mask = cv2.morphologyEx(foliage_mask, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))

    foliage_contours, _ = cv2.findContours(foliage_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    leaf_mask = np.zeros_like(foliage_mask)
    largest_contour_area = 0.0
    if foliage_contours:
        largest_foliage = max(foliage_contours, key=cv2.contourArea)
        largest_contour_area = float(cv2.contourArea(largest_foliage))
        cv2.drawContours(leaf_mask, [largest_foliage], -1, 255, thickness=cv2.FILLED)

    total_leaf_pixels = max(int(np.count_nonzero(leaf_mask)), 1)

    # --- Step B: Color masks & Excess Green (ExG) check strictly inside the leaf ---
    green_mask = cv2.bitwise_and(cv2.inRange(hsv, np.array([35, 40, 40]), np.array([85, 255, 255])), leaf_mask)
    yellow_mask = cv2.bitwise_and(cv2.inRange(hsv, np.array([20, 45, 40]), np.array([34, 255, 255])), leaf_mask)
    brown_mask = cv2.bitwise_and(cv2.inRange(hsv, np.array([5, 45, 15]), np.array([19, 255, 245])), leaf_mask)
    white_mask = cv2.bitwise_and(cv2.inRange(hsv, np.array([0, 0, 195]), np.array([180, 40, 255])), leaf_mask)

    green_pct = (np.count_nonzero(green_mask) / total_leaf_pixels) * 100.0
    yellow_pct = (np.count_nonzero(yellow_mask) / total_leaf_pixels) * 100.0
    brown_pct = (np.count_nonzero(brown_mask) / total_leaf_pixels) * 100.0
    white_pct = (np.count_nonzero(white_mask) / total_leaf_pixels) * 100.0

    # Excess Green index (2G - R - B) separates true chlorophyll foliage from skin, wood, bricks, and plastic
    r_ch = img_rgb[:, :, 0].astype(np.int16)
    g_ch = img_rgb[:, :, 1].astype(np.int16)
    b_ch = img_rgb[:, :, 2].astype(np.int16)
    exg_mask = ((2 * g_ch - r_ch - b_ch) >= 15) & (g_ch > b_ch + 5) & (leaf_mask > 0)
    exg_pct = (np.count_nonzero(exg_mask) / total_leaf_pixels) * 100.0

    leaf_area_pct = (largest_contour_area / (400.0 * 400.0)) * 100.0
    gray = cv2.cvtColor(img_rgb, cv2.COLOR_RGB2GRAY)
    leaf_texture_std = float(np.std(gray[leaf_mask > 0])) if np.any(leaf_mask > 0) else 0.0

    is_solid_wall = leaf_area_pct > 97.5 and leaf_texture_std < 10.0
    leaf_detected = (
        largest_contour_area >= 2400.0
        and not is_solid_wall
        and green_pct >= 8.0
        and exg_pct >= 10.0
        and not (brown_pct > 55.0 and green_pct < 15.0)
    )

    # --- Step C: Diseased spot counting & size (OpenCV Contours) ---
    min_spot_area = 60
    _, valid_brown_spots = _extract_valid_spots(brown_mask, min_spot_area=min_spot_area)
    brown_spot_count = len(valid_brown_spots)
    largest_brown_pct = (
        (max(cv2.contourArea(c) for c in valid_brown_spots) / total_leaf_pixels) * 100.0
        if brown_spot_count > 0
        else 0.0
    )

    # --- Step D: Rule-based classification using color + spot size/count ---
    selected_crop = crop_name if crop_name in CROP_DISEASES else "General / Other Crop"
    disease_dict = CROP_DISEASES[selected_crop]
    keys = list(disease_dict.keys())  # [Healthy, Brown/Blight, Yellow, White/Mildew]

    if brown_pct > 8.0 or (brown_spot_count >= 1 and largest_brown_pct > 5.0) or (brown_spot_count >= 3 and brown_pct > 4.0):
        diagnosis = keys[1]
    elif yellow_pct > 14.0 or (yellow_pct > 8.0 and brown_pct > 3.0):
        diagnosis = keys[2]
    elif white_pct > 12.0:
        diagnosis = keys[3]
    else:
        diagnosis = keys[0]

    # Include white mildew patches in spot detection when Powdery Mildew is diagnosed
    disease_mask = cv2.bitwise_or(brown_mask, yellow_mask)
    if diagnosis == keys[3]:
        disease_mask = cv2.bitwise_or(disease_mask, white_mask)

    disease_mask, valid_spots = _extract_valid_spots(disease_mask, min_spot_area=min_spot_area)
    spot_count = len(valid_spots)
    if spot_count > 0:
        largest_spot_area = max(cv2.contourArea(c) for c in valid_spots)
        largest_spot_pct = (largest_spot_area / total_leaf_pixels) * 100.0
    else:
        largest_spot_pct = 0.0

    # --- Step E: Edge vs. Center Location ---
    erode_kernel = np.ones((25, 25), np.uint8)
    center_zone = cv2.erode(leaf_mask, erode_kernel, iterations=1)
    edge_zone = cv2.subtract(leaf_mask, center_zone)

    edge_disease_pixels = int(np.count_nonzero(cv2.bitwise_and(disease_mask, edge_zone)))
    center_disease_pixels = int(np.count_nonzero(cv2.bitwise_and(disease_mask, center_zone)))
    total_disease_pixels = edge_disease_pixels + center_disease_pixels

    if total_disease_pixels < 100:
        spot_location = "None (Healthy)"
    elif edge_disease_pixels > center_disease_pixels * 1.3:
        spot_location = "Mostly on Leaf Edges"
    elif center_disease_pixels > edge_disease_pixels * 1.3:
        spot_location = "Mostly in Leaf Center"
    else:
        spot_location = "Spread Across Whole Leaf"

    # --- Step F: Visual overlay (background removed + red outlines on spots) ---
    annotated_leaf = cv2.bitwise_and(img_rgb, img_rgb, mask=leaf_mask)
    cv2.drawContours(annotated_leaf, valid_spots, -1, (255, 50, 50), 2)

    # Classify spot pattern in plain language
    if spot_count == 0:
        spot_pattern = "Clean / No major spots"
    elif spot_count >= 6 and largest_spot_pct < 5.0:
        spot_pattern = "Many small scattered spots"
    elif largest_spot_pct >= 8.0:
        spot_pattern = "Large spreading patch(es)"
    else:
        spot_pattern = "A few moderate spots"

    stats = {
        "Green": round(float(green_pct), 1),
        "Yellow": round(float(yellow_pct), 1),
        "Brown": round(float(brown_pct), 1),
        "White": round(float(white_pct), 1),
    }

    spot_info = {
        "count": int(spot_count),
        "largest_pct": round(float(largest_spot_pct), 1),
        "location": spot_location,
        "pattern": spot_pattern,
        "leaf_detected": bool(leaf_detected),
    }

    return diagnosis, stats, spot_info, annotated_leaf


def _encode_image_data_url(pil_or_array, fmt="PNG"):
    """Encode an image or RGB NumPy array as a base64 data URL."""
    img = Image.fromarray(pil_or_array) if isinstance(pil_or_array, np.ndarray) else pil_or_array
    buf = io.BytesIO()
    img.save(buf, format=fmt)
    b64 = base64.b64encode(buf.getvalue()).decode("ascii")
    mime = "image/jpeg" if fmt.upper() == "JPEG" else "image/png"
    return f"data:{mime};base64,{b64}"


@app.get("/")
def serve_home():
    """Serve the main web application UI."""
    index_path = os.path.join(STATIC_DIR, "index.html")
    if not os.path.exists(index_path):
        raise HTTPException(status_code=404, detail="Frontend index.html not found")
    return FileResponse(index_path)


@app.get("/api/health")
def health_check():
    """Health check endpoint."""
    return {"status": "ok", "crop_count": len(CROP_DISEASES)}


@app.get("/api/crops")
def list_crops():
    """Return all supported plant/crop names in display order."""
    return {"crops": list(CROP_DISEASES.keys())}


@app.post("/api/analyze")
async def analyze_leaf(
    crop_name: str = Form("General / Other Crop"),
    file: UploadFile = File(...),
):
    """Analyze an uploaded leaf photo and return spot metrics and treatment advice."""
    raw_bytes = await file.read()
    if not raw_bytes:
        raise HTTPException(status_code=400, detail="Empty file uploaded.")

    try:
        image = Image.open(io.BytesIO(raw_bytes))
        rgb_image = _prepare_rgb_image(image)
    except (UnidentifiedImageError, OSError, ValueError) as exc:
        raise HTTPException(
            status_code=400,
            detail="Unable to read the uploaded file as a valid image. Please upload a clear JPG or PNG photo.",
        ) from exc

    selected_crop = crop_name if crop_name in CROP_DISEASES else "General / Other Crop"
    diagnosis, stats, spot_info, annotated_leaf = extract_and_analyze_spots(rgb_image, selected_crop)
    if not spot_info["leaf_detected"]:
        raise HTTPException(
            status_code=400,
            detail=(
                "No plant leaf detected. Please upload a clear photo of a plant leaf — "
                "non-plant objects (such as hands, people, walls, or other items) cannot be analyzed."
            ),
        )

    details = CROP_DISEASES[selected_crop][diagnosis]

    preview = rgb_image.copy()
    preview.thumbnail((600, 600))

    return {
        "crop_name": selected_crop,
        "diagnosis": diagnosis,
        "is_healthy": diagnosis == "Healthy Leaf",
        "stats": stats,
        "spot_info": spot_info,
        "details": details,
        "original_image": _encode_image_data_url(preview, fmt="JPEG"),
        "annotated_image": _encode_image_data_url(annotated_leaf, fmt="PNG"),
    }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("app:app", host="127.0.0.1", port=8000, reload=True)
