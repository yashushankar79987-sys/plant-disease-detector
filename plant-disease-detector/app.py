import streamlit as st
import cv2
import numpy as np
from PIL import Image
import base64
import os
from diseases import CROP_DISEASES

# Page setup
st.set_page_config(page_title="Kisan Leaf Doctor", page_icon="🌿", layout="centered")

def set_farmer_theme(image_file="background.jpg"):
    bg_css = ""
    if os.path.exists(image_file):
        with open(image_file, "rb") as f:
            encoded = base64.b64encode(f.read()).decode()
        bg_css = f"""
        .stApp {{
            background: linear-gradient(rgba(15, 28, 18, 0.55), rgba(15, 28, 18, 0.65)),
                        url("data:image/jpg;base64,{encoded}");
            background-size: cover;
            background-position: center;
            background-attachment: fixed;
        }}
        """

    st.markdown(f"""
    <style>
        {bg_css}

        /* Clean frosted-glass main card for readability */
        .block-container {{
            background: rgba(255, 255, 255, 0.92);
            backdrop-filter: blur(10px);
            -webkit-backdrop-filter: blur(10px);
            border-radius: 18px;
            padding: 2.2rem 2.5rem;
            margin-top: 2rem;
            margin-bottom: 2rem;
            box-shadow: 0 12px 35px rgba(0, 0, 0, 0.25);
            border: 1px solid rgba(255, 255, 255, 0.6);
            max-width: 820px;
        }}

        /* Force dark, readable text inside the light card (fixes Dark Mode washout) */
        .block-container,
        .block-container p,
        .block-container li,
        .block-container label,
        .block-container span,
        .block-container div[data-testid="stMetricValue"],
        .block-container div[data-testid="stMetricLabel"],
        .block-container button[data-baseweb="tab"] p {{
            color: #1B2A21 !important;
        }}

        /* Crisp earthy headings */
        h1 {{
            color: #1B4332 !important;
            font-weight: 800 !important;
            letter-spacing: -0.5px;
            text-align: center;
        }}
        h2, h3, h4 {{
            color: #2D6A4F !important;
            font-weight: 700 !important;
        }}

        /* Primary action button styling */
        div.stButton > button[kind="primary"] {{
            background-color: #2D6A4F !important;
            border: none !important;
            border-radius: 10px !important;
            padding: 0.65rem 1.2rem !important;
            font-size: 1.05rem !important;
            font-weight: 600 !important;
            transition: all 0.2s ease;
        }}
        div.stButton > button[kind="primary"],
        div.stButton > button[kind="primary"] p,
        div.stButton > button[kind="primary"] span {{
            color: #FFFFFF !important;
        }}
        div.stButton > button[kind="primary"]:hover {{
            background-color: #1B4332 !important;
            transform: translateY(-1px);
            box-shadow: 0 6px 16px rgba(27, 67, 50, 0.35);
        }}

        /* Clean metric cards */
        div[data-testid="stMetric"] {{
            background: rgba(232, 245, 233, 0.92);
            padding: 12px 14px;
            border-radius: 12px;
            border-left: 4px solid #2D6A4F;
        }}

        /* Subtle file uploader styling */
        section[data-testid="stFileUploaderDropzone"] {{
            background-color: rgba(240, 247, 244, 0.95);
            border: 2px dashed #52B788;
            border-radius: 12px;
        }}

        /* Mobile-friendly padding */
        @media (max-width: 640px) {{
            .block-container {{
                padding: 1.2rem 1rem;
                margin-top: 0.8rem;
                border-radius: 12px;
            }}
        }}
    </style>
    """, unsafe_allow_html=True)

# Apply the custom farmer UI theme
set_farmer_theme("background.jpg")

st.title("🌿 Kisan Leaf Doctor")
st.markdown(
    "<p style='text-align:center; color:#2D3A31; font-size:1.05rem;'>"
    "Select your crop and upload a clear photo of a single leaf for a non-AI "
    "<b>spot, size, and location</b> health check."
    "</p>",
    unsafe_allow_html=True
)

# 1. Farmer selects the plant name
crop_name = st.selectbox("Step 1: Select Plant / Crop Name", list(CROP_DISEASES.keys()))

def extract_and_analyze_spots(pil_image):
    img_rgb = np.array(pil_image.convert("RGB"))
    img_rgb = cv2.resize(img_rgb, (400, 400))
    hsv = cv2.cvtColor(img_rgb, cv2.COLOR_RGB2HSV)

    # --- Step A: Isolate the leaf (remove background) ---
    sat_mask = cv2.inRange(hsv[:, :, 1], 45, 255)
    hue_mask = cv2.inRange(hsv[:, :, 0], 5, 95)
    rough_mask = cv2.bitwise_and(sat_mask, hue_mask)

    kernel = np.ones((5, 5), np.uint8)
    rough_mask = cv2.morphologyEx(rough_mask, cv2.MORPH_CLOSE, kernel)
    rough_mask = cv2.morphologyEx(rough_mask, cv2.MORPH_OPEN, kernel)

    contours, _ = cv2.findContours(rough_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    leaf_mask = np.zeros_like(rough_mask)
    if contours:
        largest_contour = max(contours, key=cv2.contourArea)
        cv2.drawContours(leaf_mask, [largest_contour], -1, 255, thickness=cv2.FILLED)
    else:
        leaf_mask = np.ones((400, 400), dtype=np.uint8) * 255

    total_leaf_pixels = max(np.count_nonzero(leaf_mask), 1)

    # --- Step B: Color masks strictly inside the leaf ---
    green_mask  = cv2.bitwise_and(cv2.inRange(hsv, np.array([35, 40, 40]), np.array([85, 255, 255])), leaf_mask)
    yellow_mask = cv2.bitwise_and(cv2.inRange(hsv, np.array([20, 45, 40]), np.array([34, 255, 255])), leaf_mask)
    brown_mask  = cv2.bitwise_and(cv2.inRange(hsv, np.array([5, 45, 20]),  np.array([19, 255, 200])), leaf_mask)
    white_mask  = cv2.bitwise_and(cv2.inRange(hsv, np.array([0, 0, 195]),  np.array([180, 40, 255])), leaf_mask)

    green_pct  = (np.count_nonzero(green_mask) / total_leaf_pixels) * 100
    yellow_pct = (np.count_nonzero(yellow_mask) / total_leaf_pixels) * 100
    brown_pct  = (np.count_nonzero(brown_mask) / total_leaf_pixels) * 100
    white_pct  = (np.count_nonzero(white_mask) / total_leaf_pixels) * 100

    # --- Step C: Diseased spot counting & size (OpenCV Contours) ---
    disease_mask = cv2.bitwise_or(brown_mask, yellow_mask)
    disease_mask = cv2.morphologyEx(disease_mask, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))

    spot_contours, _ = cv2.findContours(disease_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    # Filter out tiny noise specks (keep spots >= 60 pixels)
    min_spot_area = 60
    valid_spots = [c for c in spot_contours if cv2.contourArea(c) >= min_spot_area]
    spot_count = len(valid_spots)

    if spot_count > 0:
        largest_spot_area = max(cv2.contourArea(c) for c in valid_spots)
        largest_spot_pct = (largest_spot_area / total_leaf_pixels) * 100
    else:
        largest_spot_pct = 0.0

    # --- Step D: Edge vs. Center Location ---
    erode_kernel = np.ones((25, 25), np.uint8)
    center_zone = cv2.erode(leaf_mask, erode_kernel, iterations=1)
    edge_zone = cv2.subtract(leaf_mask, center_zone)

    edge_disease_pixels = np.count_nonzero(cv2.bitwise_and(disease_mask, edge_zone))
    center_disease_pixels = np.count_nonzero(cv2.bitwise_and(disease_mask, center_zone))
    total_disease_pixels = edge_disease_pixels + center_disease_pixels

    if total_disease_pixels < 100:
        spot_location = "None (Healthy)"
    elif edge_disease_pixels > center_disease_pixels * 1.3:
        spot_location = "Mostly on Leaf Edges"
    elif center_disease_pixels > edge_disease_pixels * 1.3:
        spot_location = "Mostly in Leaf Center"
    else:
        spot_location = "Spread Across Whole Leaf"

    # --- Step E: Visual overlay (background removed + red outlines on spots) ---
    annotated_leaf = cv2.bitwise_and(img_rgb, img_rgb, mask=leaf_mask)
    cv2.drawContours(annotated_leaf, valid_spots, -1, (255, 50, 50), 2)

    # --- Step F: Rule-based classification using color + spot size/count ---
    disease_dict = CROP_DISEASES[crop_name]
    keys = list(disease_dict.keys())  # [Healthy, Brown/Blight, Yellow, White/Mildew]

    if brown_pct > 10 or (spot_count >= 1 and largest_spot_pct > 8):
        diagnosis = keys[1]
    elif yellow_pct > 14 or (spot_count >= 5 and brown_pct > 4):
        diagnosis = keys[2]
    elif white_pct > 12:
        diagnosis = keys[3]
    else:
        diagnosis = keys[0]

    # Classify spot pattern in plain language
    if spot_count == 0:
        spot_pattern = "Clean / No major spots"
    elif spot_count >= 6 and largest_spot_pct < 5:
        spot_pattern = "Many small scattered spots"
    elif largest_spot_pct >= 8:
        spot_pattern = "Large spreading patch(es)"
    else:
        spot_pattern = "A few moderate spots"

    stats = {
        "Green": round(green_pct, 1),
        "Yellow": round(yellow_pct, 1),
        "Brown": round(brown_pct, 1),
        "White": round(white_pct, 1),
    }

    spot_info = {
        "count": spot_count,
        "largest_pct": round(largest_spot_pct, 1),
        "location": spot_location,
        "pattern": spot_pattern,
    }

    return diagnosis, stats, spot_info, annotated_leaf

# 2. Upload leaf image
uploaded_file = st.file_uploader("Step 2: Upload a leaf photo (JPG, JPEG, PNG)", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)

    if st.button("Check Plant Health", type="primary", use_container_width=True):
        diagnosis, stats, spot_info, annotated_leaf = extract_and_analyze_spots(image)
        details = CROP_DISEASES[crop_name][diagnosis]

        img_col1, img_col2 = st.columns(2)
        with img_col1:
            st.image(image, caption="Original Photo", use_container_width=True)
        with img_col2:
            st.image(annotated_leaf, caption="Detected Leaf & Diseased Spots (Red Outline)", use_container_width=True)

        st.divider()
        st.subheader(f"Plant: {crop_name}")
        if diagnosis == "Healthy Leaf":
            st.success(f"### Result: {diagnosis}")
        else:
            st.warning(f"### Possible Issue: {diagnosis}")

        # Spot Analysis Metrics
        st.markdown("#### 🔎 Diseased Spot Analysis")
        s1, s2, s3 = st.columns(3)
        s1.metric("Spots Detected", spot_info["count"])
        s2.metric("Largest Spot Size", f"{spot_info['largest_pct']}% of leaf")
        s3.metric("Location", spot_info["location"])
        st.caption(f"**Pattern:** {spot_info['pattern']}")

        # Reason & Cause
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("#### 🔍 Why this was detected")
            st.write(details["reason"])
        with col2:
            st.markdown("#### 🦠 Likely Cause")
            st.write(details["cause"])

        # Natural vs Scientific Solutions Tabs
        st.markdown("#### ✅ Recommended Solutions")
        tab_natural, tab_scientific = st.tabs(["🌿 Natural / Home Remedies", "🧪 Scientific / Chemical Solutions"])

        with tab_natural:
            for item in details.get("natural_solutions", []):
                st.markdown(f"- {item}")

        with tab_scientific:
            for item in details.get("scientific_solutions", []):
                st.markdown(f"- {item}")
            st.caption("⚠️ Always follow the dosage, safety gear, and waiting-period instructions printed on the product label. Consider confirming with a local agricultural officer before applying chemicals.")

        # Leaf Color Breakdown
        st.markdown("#### 📊 Leaf Color Breakdown (Leaf Only)")
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Green", f"{stats['Green']}%")
        c2.metric("Yellow", f"{stats['Yellow']}%")
        c3.metric("Brown", f"{stats['Brown']}%")
        c4.metric("White", f"{stats['White']}%")