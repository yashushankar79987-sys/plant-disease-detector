# Complete 50-Plant + General Database for Kisan Leaf Doctor
# Compatible with app.py: order is always [Healthy, Brown/Blight, Yellow/Stress, White/Mildew]

def _build_entry(brown_name, brown_cause, yellow_name, yellow_cause, white_name, white_cause, extra_nat=None, extra_sci=None):
    nat_extra = [extra_nat] if extra_nat else []
    sci_extra = [extra_sci] if extra_sci else []
    return {
        "Healthy Leaf": {
            "reason": "The leaf is mostly vibrant green with minimal discoloration or spots.",
            "cause": "Balanced watering, good sunlight, healthy soil, and low pest/disease pressure.",
            "natural_solutions": [
                "Continue watering at the soil base rather than wetting the leaves.",
                "Apply well-rotted compost or vermicompost regularly to keep soil strong.",
                "Inspect the underside of leaves once a week for early signs of pests."
            ],
            "scientific_solutions": [
                "No chemical spray or fungicide is currently required.",
                "Maintain a balanced NPK fertilizer schedule suited to the crop's growth stage.",
                "Ensure proper plant spacing for airflow to reduce future disease risk."
            ]
        },
        brown_name: {
            "reason": "Brown, dark, or necrotic spots/patches were detected on the leaf surface.",
            "cause": brown_cause,
            "natural_solutions": [
                "Remove and destroy badly affected leaves away from the field (do not compost).",
                "Water strictly at the base early in the morning so leaves stay dry.",
                "Spray diluted neem oil (5 ml + a few drops of mild liquid soap in 1L water) every 7–10 days.",
                "Apply mulch around the base to prevent soil-borne spores from splashing up."
            ] + nat_extra,
            "scientific_solutions": [
                "Spray a protective fungicide such as Mancozeb or Copper Oxychloride as per label directions.",
                "For severe fungal spread, systemic fungicides (e.g., Azoxystrobin or Propiconazole) may be used as advised by an agri-officer.",
                "Rotate fungicide groups across sprays to prevent resistance."
            ] + sci_extra
        },
        yellow_name: {
            "reason": "A high percentage of yellow discoloration was detected across the leaf.",
            "cause": yellow_cause,
            "natural_solutions": [
                "Check soil drainage and let the top layer dry out before watering again.",
                "Top-dress with well-rotted cow dung manure, vermicompost, or organic compost.",
                "Spray diluted Epsom salt (1 tsp in 1L water) if yellowing appears between green veins.",
                "Check the underside of leaves for whiteflies, aphids, or mites; use neem oil + soap spray if found."
            ],
            "scientific_solutions": [
                "Apply a balanced water-soluble NPK fertilizer (e.g., 19:19:19) or Nitrogen (Urea) if deficient.",
                "Use a chelated micronutrient foliar spray (Iron, Zinc, Magnesium) if yellowing persists.",
                "If yellowing comes with leaf curling or stunting, consult a local agricultural clinic to rule out viral infection."
            ]
        },
        white_name: {
            "reason": "Noticeable white, pale, or powdery patches were detected on the leaf.",
            "cause": white_cause,
            "natural_solutions": [
                "Prune crowded foliage or space plants better to increase sunlight and airflow.",
                "Spray baking soda solution (1 tbsp baking soda + ½ tsp mild soap in 1L water) early in the morning.",
                "Apply diluted neem oil spray once a week in the evening."
            ],
            "scientific_solutions": [
                "Apply Wettable Sulfur (80% WP) according to the manufacturer's label dosage.",
                "For stubborn infections, systemic fungicides like Hexaconazole or Carbendazim are commonly recommended.",
                "Avoid spraying sulfur during peak afternoon heat to prevent leaf burn."
            ]
        }
    }


CROP_DISEASES = {
    # --- Vegetables (1–15) ---
    "Tomato": _build_entry(
        "Early Blight / Leaf Spot", "Fungal infection (Alternaria), spread by wet leaves and warm weather.",
        "Yellowing / Chlorosis", "Nitrogen/magnesium deficiency, overwatering, or early viral/root stress.",
        "Powdery Mildew", "Fungal spores thriving in humid, crowded conditions."
    ),
    "Potato": _build_entry(
        "Late / Early Blight", "Fungal/oomycete blight caused by cool, wet, and humid conditions.",
        "Yellowing / Nutrient Stress", "Poor drainage, Nitrogen/Magnesium deficiency, or aging leaves.",
        "Powdery Mildew", "Dry days with cool, humid nights.",
        extra_sci="During active late blight, Metalaxyl + Mancozeb is widely used."
    ),
    "Chilli (Pepper)": _build_entry(
        "Leaf Spot / Anthracnose", "Fungal infection (Cercospora or Colletotrichum) in warm, wet weather.",
        "Yellowing / Leaf Curl Stress", "Overwatering, micronutrient shortage, or virus spread by whiteflies/thrips.",
        "Powdery Mildew", "Fungal infection common in warm days and humid nights."
    ),
    "Brinjal (Eggplant)": _build_entry(
        "Phomopsis Blight / Leaf Spot", "Fungal infection causing brown circular spots with gray centers.",
        "Yellowing / Little Leaf Stress", "Nutrient deficiency, poor drainage, or leafhopper-borne stress.",
        "Powdery Mildew", "White fungal growth on older leaves in humid conditions."
    ),
    "Onion": _build_entry(
        "Purple Blotch / Leaf Blight", "Fungal infection (Alternaria porri) favored by high humidity and thrips.",
        "Yellowing / Tip Burn", "Overwatering, Nitrogen/Sulfur deficiency, or heavy thrips feeding.",
        "Downy Mildew", "Oomycete mildew favored by cool, damp mornings.",
        extra_sci="Add a sticker/spreader to sprays since onion leaves are waxy."
    ),
    "Garlic": _build_entry(
        "Purple Blotch / Rust", "Fungal infection thriving in wet, humid conditions.",
        "Yellowing / Bulb Stress", "Waterlogging, Nitrogen deficiency, or root rot.",
        "Downy Mildew", "Pale dusty fungal growth during cool, wet weather."
    ),
    "Cabbage": _build_entry(
        "Black Rot / Leaf Spot", "Bacterial/fungal infection causing brown V-shaped or circular lesions.",
        "Yellowing / Clubroot or Stress", "Nutrient deficiency, poor drainage, or root disease.",
        "Downy Mildew", "Whitish fuzzy growth on leaves in cool, moist conditions."
    ),
    "Cauliflower": _build_entry(
        "Alternaria Leaf Spot / Black Rot", "Fungal or bacterial infection favored by rain and overhead watering.",
        "Yellowing / Boron or N Deficiency", "Poor soil nutrition or waterlogged roots.",
        "Downy Mildew", "Fungal growth under cool, humid mornings."
    ),
    "Carrot": _build_entry(
        "Alternaria Leaf Blight", "Fungal blight turning older leaf edges dark brown.",
        "Yellowing / Root Stress", "Overwatering, compacted soil, or Aster yellows.",
        "Powdery Mildew", "White dusty coating in warm, dry days with humid nights."
    ),
    "Radish": _build_entry(
        "Leaf Spot / Black Leaf", "Fungal spot spreading in damp foliage.",
        "Yellowing / Nutrient Stress", "Crowded roots, Nitrogen shortage, or overwatering.",
        "White Rust / Powdery Mildew", "White blister-like pustules or powdery coating in cool humidity."
    ),
    "Okra (Ladyfinger)": _build_entry(
        "Cercospora Leaf Spot", "Fungal spots turning leaves brown and prematurely dropping them.",
        "Yellowing / Yellow Vein Mosaic", "Viral stress spread by whiteflies or nutrient shortage.",
        "Powdery Mildew", "Fungal powdery patches in humid weather."
    ),
    "Cucumber": _build_entry(
        "Angular Leaf Spot / Anthracnose", "Bacterial or fungal lesions causing dry brown patches.",
        "Yellowing / Mosaic or N Deficiency", "Sucking pests, overwatering, or viral infection.",
        "Powdery Mildew", "Very common white dusty coating on cucumber leaves."
    ),
    "Pumpkin": _build_entry(
        "Anthracnose / Leaf Blight", "Fungal infection causing tan to dark brown patches.",
        "Yellowing / Nutrient or Water Stress", "Poor drainage or low Nitrogen/Potassium.",
        "Powdery Mildew", "White powdery fungus spreading fast in humid weather."
    ),
    "Bitter Gourd": _build_entry(
        "Cercospora Leaf Spot", "Fungal infection creating brown spots on foliage.",
        "Yellowing / Mosaic Virus Stress", "Whitefly/aphid attack or root waterlogging.",
        "Powdery / Downy Mildew", "Pale dusty fungal patches on upper or lower leaf surfaces."
    ),
    "Bottle Gourd": _build_entry(
        "Anthracnose / Leaf Spot", "Fungal disease thriving in warm, rainy weather.",
        "Yellowing / Water or Pest Stress", "Overwatering or sucking insect infestation.",
        "Powdery Mildew", "White coating on leaves reducing photosynthesis."
    ),

    # --- Grains, Pulses & Oilseeds (16–30) ---
    "Rice (Paddy)": _build_entry(
        "Rice Blast / Brown Spot", "Fungal infection (Magnaporthe/Bipolaris), high humidity and excess Urea.",
        "Yellowing / N or Zinc Deficiency", "Low Nitrogen/Zinc, stagnant water, or Tungro virus.",
        "Sheath / Fungal Coating", "Dense planting and high humidity promoting surface fungi.",
        extra_sci="For Rice Blast, Tricyclazole is commonly recommended by agri-officers."
    ),
    "Wheat": _build_entry(
        "Leaf Rust / Brown Blight", "Fungal rust or blight favored by cool mornings and dew.",
        "Yellowing / Stripe Rust or N Stress", "Nitrogen/Sulfur deficiency, waterlogging, or yellow rust.",
        "Powdery Mildew", "Dense crops with cool, humid weather."
    ),
    "Maize (Corn)": _build_entry(
        "Leaf Blight / Brown Spot", "Fungal blight spreading in warm, humid weather.",
        "Yellowing / Nitrogen Deficiency", "Low Nitrogen (V-shaped yellowing) or poor drainage.",
        "Downy / Powdery Mildew", "Whitish streaks or powdery patches from morning dew."
    ),
    "Cotton": _build_entry(
        "Leaf Spot / Bacterial Blight", "Fungal or bacterial spots in warm, rainy periods.",
        "Yellowing / Mg Deficiency or Pests", "Magnesium/N shortage, waterlogging, or whiteflies/jassids.",
        "Grey / Powdery Mildew", "Fungal Ramularia mildew in cool, humid weather."
    ),
    "Sugarcane": _build_entry(
        "Red Rot / Brown Leaf Spot", "Fungal infection causing reddish-brown lesions on leaves.",
        "Yellowing / Iron Chlorosis", "Iron/Nitrogen deficiency or poor soil drainage.",
        "Downy Mildew", "Pale white stripes or dusty growth in humid weather."
    ),
    "Soybean": _build_entry(
        "Leaf Spot / Soybean Rust", "Fungal rust or brown spot spreading in warm humidity.",
        "Yellowing / Mosaic or Fe Deficiency", "Iron deficiency or yellow mosaic virus spread by whiteflies.",
        "Powdery Mildew", "White dusty fungal growth on older leaves."
    ),
    "Groundnut (Peanut)": _build_entry(
        "Tikka Leaf Spot / Rust", "Fungal Cercospora spots causing premature leaf drop.",
        "Yellowing / Iron or N Deficiency", "Alkaline soil Iron shortage or root rot.",
        "Pale Fungal Coating", "High humidity and dense foliage stress."
    ),
    "Sunflower": _build_entry(
        "Alternaria Leaf Blight / Rust", "Fungal infection creating dark brown concentric spots.",
        "Yellowing / Nutrient Stress", "Nitrogen shortage or waterlogged roots.",
        "Powdery / Downy Mildew", "White dusty patches on upper or lower leaf surfaces."
    ),
    "Mustard": _build_entry(
        "Alternaria Blight", "Fungal black/brown spots on leaves and pods.",
        "Yellowing / Nutrient or Water Stress", "Sulfur/Nitrogen shortage or poor drainage.",
        "White Rust / Powdery Mildew", "White chalky pustules or powdery coating in cool humidity."
    ),
    "Chickpea (Chana)": _build_entry(
        "Ascochyta Blight / Leaf Spot", "Fungal brown lesions spreading during cool, wet weather.",
        "Yellowing / Fusarium Wilt Stress", "Root rot, poor drainage, or soil-borne wilt.",
        "Powdery Mildew", "White powdery patches in late-season humidity."
    ),
    "Pigeon Pea (Tur/Arhar)": _build_entry(
        "Leaf Spot / Blight", "Fungal brown spots spreading during rainy periods.",
        "Yellowing / Sterility Mosaic or Wilt", "Mite-transmitted mosaic or waterlogged roots.",
        "Powdery Mildew", "White fungal dust on leaves in cool nights."
    ),
    "Green Gram (Moong)": _build_entry(
        "Cercospora Leaf Spot", "Fungal infection producing brown-gray leaf spots.",
        "Yellowing / Yellow Mosaic Virus", "Viral disease spread by whiteflies.",
        "Powdery Mildew", "White dusty coating in cool, humid evenings."
    ),
    "Black Gram (Urad)": _build_entry(
        "Leaf Spot / Web Blight", "Fungal infection favored by continuous rain.",
        "Yellowing / Yellow Mosaic Virus", "Whitefly-spread virus or nutrient stress.",
        "Powdery Mildew", "White fungal patches reducing yield."
    ),
    "Sorghum (Jowar)": _build_entry(
        "Leaf Blight / Anthracnose", "Fungal reddish-brown lesions during warm, wet weather.",
        "Yellowing / Iron or N Deficiency", "Nutrient deficiency or waterlogging.",
        "Downy Mildew", "White dusty fungal growth on young leaves."
    ),
    "Pearl Millet (Bajra)": _build_entry(
        "Leaf Spot / Rust", "Fungal brown/rust pustules on leaves.",
        "Yellowing / Nutrient Stress", "Low Nitrogen or root stress.",
        "Downy Mildew (Green Ear)", "Whitish downy fungal growth under leaves in high humidity."
    ),

    # --- Fruits (31–44) ---
    "Mango": _build_entry(
        "Anthracnose / Leaf Spot", "Fungal infection (Colletotrichum) thriving in warm, rainy weather.",
        "Yellowing / Nutrient Deficiency", "Iron, Zinc, or Nitrogen deficiency, or waterlogging.",
        "Powdery Mildew", "Fungal infection common during cool nights and flowering."
    ),
    "Banana": _build_entry(
        "Sigatoka Leaf Spot", "Fungal streaks/oval spots favored by high humidity and rain.",
        "Yellowing / K Deficiency or Wilt", "Potassium shortage, poor drainage, or Fusarium wilt.",
        "Pale Coating / Pest Stress", "Mealybugs, mites, or mild surface fungal growth."
    ),
    "Apple": _build_entry(
        "Apple Scab / Leaf Spot", "Fungal infection causing dark olive-brown velvety spots.",
        "Yellowing / Iron Chlorosis or Stress", "Overwatering, Iron deficiency, or early leaf drop.",
        "Powdery Mildew", "White powdery fungus on young shoots and leaves."
    ),
    "Grapes": _build_entry(
        "Anthracnose / Black Rot", "Fungal dark brown spots spreading in damp vineyards.",
        "Yellowing / Magnesium or Fe Shortage", "Poor drainage or micronutrient deficiency.",
        "Powdery / Downy Mildew", "White powdery coating on upper or fuzzy growth on lower leaf."
    ),
    "Citrus (Orange/Lemon)": _build_entry(
        "Citrus Canker / Leaf Spot", "Bacterial or fungal brown raised lesions with halos.",
        "Yellowing / Greening or Fe Shortage", "Iron/Zinc deficiency or citrus greening stress.",
        "Powdery Mildew", "White fungal dust on young tender shoots."
    ),
    "Papaya": _build_entry(
        "Anthracnose / Leaf Spot", "Fungal spots turning leaves brown and dry.",
        "Yellowing / Ring Spot or Water Stress", "Root rot from overwatering or aphid-spread virus.",
        "Powdery Mildew", "White powdery patches on lower/upper leaves."
    ),
    "Guava": _build_entry(
        "Anthracnose / Algal Leaf Spot", "Fungal or algal brown/rusty patches in humid weather.",
        "Yellowing / Wilt or Zinc Deficiency", "Poor drainage, Zinc deficiency, or root stress.",
        "Pale Surface Coating", "Sooty/powdery surface fungi or sucking pest buildup."
    ),
    "Pomegranate": _build_entry(
        "Bacterial Blight / Leaf Spot", "Dark brown/black oily spots on leaves and fruits.",
        "Yellowing / Nutrient or Water Stress", "Irregular watering or Iron/Zinc shortage.",
        "Powdery Mildew", "White dusty growth on young leaves and buds."
    ),
    "Watermelon": _build_entry(
        "Anthracnose / Gummy Stem Blight", "Fungal brown lesions spreading rapidly in warm rain.",
        "Yellowing / Overwatering or Virus", "Soggy soil, Nitrogen shortage, or whitefly stress.",
        "Powdery Mildew", "White powdery fungus covering mature leaves."
    ),
    "Strawberry": _build_entry(
        "Leaf Spot / Leaf Scorch", "Fungal purple-brown spots drying out leaf edges.",
        "Yellowing / Iron Chlorosis", "Alkaline soil Iron shortage or soggy roots.",
        "Powdery Mildew", "White powdery coating curling leaf edges upward."
    ),
    "Coconut": _build_entry(
        "Leaf Blight / Grey Leaf Spot", "Fungal infection drying leaf tips into brown patches.",
        "Yellowing / Root Wilt or Mg Shortage", "Magnesium/Potassium deficiency or root wilt.",
        "White Scale / Fungal Coating", "Scale insects or whitefly clusters on leaf undersides."
    ),
    "Pineapple": _build_entry(
        "Black Rot / Leaf Spot", "Fungal infection entering through leaf wounds in wet weather.",
        "Yellowing / Mealybug Wilt or Stress", "Mealybug feeding or waterlogged roots.",
        "White Mealybug Coating", "Waxy white clusters at leaf bases."
    ),
    "Sapota (Chikoo)": _build_entry(
        "Leaf Spot / Blight", "Fungal brown spots common in monsoon humidity.",
        "Yellowing / Nutrient Stress", "Poor drainage or Nitrogen/Iron deficiency.",
        "Powdery / Sooty Coating", "Surface fungus linked to humidity or sucking pests."
    ),
    "Custard Apple": _build_entry(
        "Anthracnose / Leaf Spot", "Fungal dark brown patches during warm, wet weather.",
        "Yellowing / Water or Nutrient Stress", "Overwatering or low organic matter.",
        "White Mealybug / Mildew", "Powdery white pest clusters or mild mildew."
    ),

    # --- Cash, Plantation & Garden Plants (45–50 + General) ---
    "Coffee": _build_entry(
        "Coffee Leaf Rust / Brown Eye Spot", "Fungal rust or Cercospora spots in humid shade.",
        "Yellowing / Nitrogen or Mg Shortage", "Heavy bearing stress or nutrient deficiency.",
        "White Mealybug / Mildew", "Sap-sucking pests or surface fungal growth."
    ),
    "Tea": _build_entry(
        "Blister Blight / Grey Blight", "Fungal brown/gray lesions during cloudy, wet periods.",
        "Yellowing / Nutrient or Drainage Stress", "Waterlogging or Magnesium/Nitrogen shortage.",
        "White Surface Coating", "High-humidity fungal or scale pest buildup."
    ),
    "Ginger": _build_entry(
        "Leaf Spot / Soft Rot Stress", "Fungal brown spots with yellow halos in wet monsoon.",
        "Yellowing / Rhizome Rot or N Stress", "Poor drainage causing root/rhizome rot.",
        "Pale Fungal Coating", "Excess shade and high moisture stress."
    ),
    "Turmeric": _build_entry(
        "Leaf Blotch / Leaf Spot", "Fungal brown blotches drying out leaves prematurely.",
        "Yellowing / Rhizome Rot or Fe Shortage", "Waterlogging or Iron/Nitrogen deficiency.",
        "Pale Surface Coating", "Damp, crowded canopy promoting surface fungi."
    ),
    "Rose": _build_entry(
        "Black Spot / Leaf Blight", "Fungal black/brown spots causing leaf drop.",
        "Yellowing / Overwatering or Fe Shortage", "Soggy pots, Nitrogen/Iron deficiency, or spider mites.",
        "Powdery Mildew", "Very common white dusty coating on rose buds and leaves."
    ),
    "Spinach": _build_entry(
        "Leaf Spot / Anthracnose", "Fungal tan/brown spots on tender leaves.",
        "Yellowing / Nitrogen or Water Stress", "Overwatering or depleted soil nutrients.",
        "Downy Mildew", "Pale yellow/white fuzzy growth on leaf undersides."
    ),
    "General / Other Crop": _build_entry(
        "Leaf Spot / Rot", "Fungal or bacterial leaf spot, or sunburn damage.",
        "Yellowing / Nutrient or Water Stress", "Overwatering, poor drainage, or Nitrogen deficiency.",
        "Powdery Mildew", "High humidity and poor air circulation."
    ),
    # --- Additional 50 Plants (51–100) ---
    "Beetroot": _build_entry(
        "Cercospora Leaf Spot", "Fungal brown spots with reddish borders in warm, damp weather.",
        "Yellowing / Boron or N Shortage", "Nutrient deficiency or waterlogged soil.",
        "Powdery Mildew", "White dusty fungal growth on older leaves."
    ),
    "Sweet Potato": _build_entry(
        "Leaf Spot / Alternaria Blight", "Fungal dark brown spots during rainy seasons.",
        "Yellowing / Feathery Mottle or Stress", "Overwatering, Nitrogen shortage, or viral stress.",
        "White Rust / Pale Coating", "Whitish blister-like spots on leaf undersides."
    ),
    "Turnip": _build_entry(
        "Black Spot / Anthracnose", "Fungal lesions drying leaf edges into brown patches.",
        "Yellowing / Nutrient Stress", "Crowded planting or low Nitrogen.",
        "Powdery / Downy Mildew", "White powdery or fuzzy coating in cool humidity."
    ),
    "Broccoli": _build_entry(
        "Alternaria Leaf Spot / Black Rot", "Fungal or bacterial spots spreading via rain splash.",
        "Yellowing / Nutrient Deficiency", "Poor drainage or low Boron/Nitrogen.",
        "Downy Mildew", "Pale fuzzy fungal growth in cool, moist mornings."
    ),
    "Green Peas": _build_entry(
        "Ascochyta Blight / Leaf Spot", "Dark brown spots on leaves and pods in wet weather.",
        "Yellowing / Root Rot or Wilt", "Soggy soil or soil-borne fungal wilt.",
        "Powdery Mildew", "Very common white dusty coating on pea foliage."
    ),
    "French Beans": _build_entry(
        "Angular Leaf Spot / Rust", "Fungal brown or rust-colored spots in humid conditions.",
        "Yellowing / Mosaic Virus Stress", "Aphid/whitefly virus or waterlogging.",
        "Powdery Mildew", "White powdery coating reducing pod yield."
    ),
    "Cluster Bean (Guar)": _build_entry(
        "Alternaria Leaf Spot / Blight", "Fungal dark brown lesions in monsoon humidity.",
        "Yellowing / Bacterial Blight Stress", "Poor drainage or nutrient shortage.",
        "Powdery Mildew", "White fungal dust covering leaves."
    ),
    "Cowpea (Lobia)": _build_entry(
        "Cercospora Leaf Spot", "Fungal brown circular spots causing leaf drop.",
        "Yellowing / Mosaic Virus", "Viral stress spread by aphids or whiteflies.",
        "Powdery Mildew", "White dusty fungal growth in cool nights."
    ),
    "Coriander (Dhania)": _build_entry(
        "Stem Gall / Leaf Blight", "Fungal brown blighting favored by cool, damp soil.",
        "Yellowing / Root Stress", "Overwatering or depleted soil nutrients.",
        "Powdery Mildew", "White powdery coating on tender leaves and stems."
    ),
    "Fenugreek (Methi)": _build_entry(
        "Cercospora Leaf Spot", "Fungal tan/brown spots on leaves.",
        "Yellowing / Root Rot Stress", "Excessive watering or poor drainage.",
        "Powdery Mildew", "White fungal dust common in humid weather."
    ),
    "Mint (Pudina)": _build_entry(
        "Mint Rust / Leaf Spot", "Fungal reddish-brown spots under leaves.",
        "Yellowing / Waterlogging", "Soggy soil or low sunlight.",
        "Powdery Mildew", "White dusty coating in crowded, shady beds."
    ),
    "Curry Leaf": _build_entry(
        "Leaf Spot / Dieback", "Fungal brown spots drying leaf tips.",
        "Yellowing / Iron or N Deficiency", "Alkaline soil, poor drainage, or scale pests.",
        "White Scale / Sooty Coating", "Pale scale clusters or mildew in humid shade."
    ),
    "Drumstick (Moringa)": _build_entry(
        "Cercospora Leaf Spot", "Fungal brown spots causing yellowing and leaf drop.",
        "Yellowing / Waterlogging", "Excessive soil moisture around roots.",
        "Powdery Mildew", "White dusty patches in cool, damp weather."
    ),
    "Ridge Gourd (Turai)": _build_entry(
        "Anthracnose / Leaf Spot", "Fungal brown patches during rainy season.",
        "Yellowing / Mosaic or Nutrient Stress", "Sucking pests or low Nitrogen.",
        "Powdery / Downy Mildew", "White dusty or pale fuzzy leaf coating."
    ),
    "Snake Gourd": _build_entry(
        "Leaf Spot / Blight", "Fungal brown lesions spreading in high humidity.",
        "Yellowing / Water or Pest Stress", "Poor drainage or whitefly attack.",
        "Powdery Mildew", "White fungal powder on upper leaf surfaces."
    ),
    "Ash Gourd": _build_entry(
        "Anthracnose / Leaf Spot", "Fungal tan-brown spots on leaves.",
        "Yellowing / Nutrient Deficiency", "Overwatering or low organic matter.",
        "Powdery / Downy Mildew", "White powdery fungus spreading in humid weather."
    ),
    "Muskmelon": _build_entry(
        "Alternaria Leaf Blight", "Fungal brown concentric spots on older leaves.",
        "Yellowing / Water or Viral Stress", "Soggy roots or aphid-spread mosaic.",
        "Powdery Mildew", "White dusty fungal growth on leaves."
    ),
    "Capsicum (Bell Pepper)": _build_entry(
        "Cercospora Leaf Spot", "Fungal brown spots with pale centers.",
        "Yellowing / Leaf Curl or Mg Shortage", "Thrips/whitefly stress or Magnesium deficiency.",
        "Powdery Mildew", "White powdery patches in humid greenhouses/fields."
    ),
    "Lettuce": _build_entry(
        "Septoria Leaf Spot / Tip Burn", "Fungal brown spots or dry burned leaf margins.",
        "Yellowing / Water or N Stress", "Overwatering or low Nitrogen.",
        "Downy Mildew", "White fuzzy growth on leaf undersides in cool humidity."
    ),
    "Celery": _build_entry(
        "Early / Late Blight", "Fungal brown lesions spreading across stalks and leaves.",
        "Yellowing / Nutrient Deficiency", "Low Nitrogen/Magnesium or water stress.",
        "Powdery Mildew", "White dusty coating in crowded beds."
    ),
    "Pomegranate (Wild/Dwarf)": _build_entry(
        "Leaf Spot / Blight", "Fungal brown spots in monsoon humidity.",
        "Yellowing / Iron Shortage", "Poor drainage or micronutrient deficiency.",
        "Powdery Mildew", "White fungal dust on young shoots."
    ),
    "Jackfruit": _build_entry(
        "Leaf Spot / Dieback", "Fungal dark brown blotches during wet weather.",
        "Yellowing / Drainage Stress", "Waterlogging around roots.",
        "Pale Fungal / Mealybug Coating", "Surface fungus or white mealybug clusters."
    ),
    "Litchi": _build_entry(
        "Leaf Spot / Blight", "Fungal brown lesions on mature leaves.",
        "Yellowing / Micronutrient Shortage", "Zinc/Iron deficiency or drought stress.",
        "White Erineum / Mildew", "Pale fuzzy patches caused by mites or fungi."
    ),
    "Amla (Indian Gooseberry)": _build_entry(
        "Rust / Leaf Spot", "Fungal dark brown/rust pustules on leaflets.",
        "Yellowing / Nutrient Stress", "Low organic matter or poor drainage.",
        "Powdery Mildew", "White powdery coating on new flushes."
    ),
    "Fig (Anjeer)": _build_entry(
        "Fig Rust / Leaf Spot", "Fungal reddish-brown spots under leaves.",
        "Yellowing / Overwatering", "Soggy soil or root stress.",
        "White Scale / Mildew", "Pale waxy scale insects or mild mildew."
    ),
    "Dates (Date Palm)": _build_entry(
        "Graphiola Leaf Spot", "Fungal dark brown spots on older fronds.",
        "Yellowing / Nutrient Deficiency", "Potassium/Magnesium shortage.",
        "White Scale Coating", "Pale scale clusters on frond surfaces."
    ),
    "Cashew": _build_entry(
        "Anthracnose / Leaf Spot", "Fungal reddish-brown lesions on young leaves.",
        "Yellowing / Nutrient Stress", "Poor soil fertility or drought.",
        "Powdery Mildew", "White fungal dust on new shoots and flowers."
    ),
    "Almond": _build_entry(
        "Shot Hole / Leaf Blight", "Fungal brown spots that drop out leaving holes.",
        "Yellowing / Iron Chlorosis", "Alkaline soil or waterlogging.",
        "Powdery Mildew", "White powdery patches on young leaves."
    ),
    "Pecan / Walnut": _build_entry(
        "Leaf Blotch / Anthracnose", "Fungal dark brown patches in damp weather.",
        "Yellowing / Zinc Deficiency", "Low soil Zinc or poor drainage.",
        "Powdery Mildew", "White dusty fungal growth on foliage."
    ),
    "Peach": _build_entry(
        "Shot Hole / Leaf Spot", "Fungal brown lesions on leaves.",
        "Yellowing / Iron or N Deficiency", "Poor soil nutrition or wet roots.",
        "Powdery Mildew", "White powdery fungus on new shoots."
    ),
    "Plum": _build_entry(
        "Leaf Spot / Rust", "Fungal brown spots causing early leaf drop.",
        "Yellowing / Nutrient Stress", "Low Nitrogen or Iron.",
        "Powdery Mildew", "White dusty coating in humid weather."
    ),
    "Pear": _build_entry(
        "Pear Scab / Leaf Spot", "Fungal dark olive-brown lesions.",
        "Yellowing / Iron Chlorosis", "Alkaline soil or overwatering.",
        "Powdery Mildew", "White fungal coating on tender tips."
    ),
    "Black Pepper": _build_entry(
        "Anthracnose / Leaf Spot", "Fungal dark brown spots in monsoon rain.",
        "Yellowing / Slow Wilt Stress", "Poor drainage or nematode/root rot.",
        "Pale Surface Coating", "Humidity-driven surface fungi or mealybugs."
    ),
    "Cardamom": _build_entry(
        "Leaf Blotch / Leaf Spot", "Fungal dark brown blotches in heavy shade.",
        "Yellowing / Katte Virus or Drainage", "Aphid-spread virus or soggy soil.",
        "Pale Fungal Coating", "Excess shade and high moisture stress."
    ),
    "Clove": _build_entry(
        "Leaf Spot / Blight", "Fungal reddish-brown spots on leaves.",
        "Yellowing / Root Stress", "Poor drainage or drought.",
        "Pale Surface Coating", "Surface fungus in dense, humid canopies."
    ),
    "Nutmeg": _build_entry(
        "Leaf Spot / Shot Hole", "Fungal brown spots in wet weather.",
        "Yellowing / Nutrient Deficiency", "Low Nitrogen/Potassium or waterlogging.",
        "Pale Surface Coating", "High-humidity fungal buildup."
    ),
    "Cinnamon": _build_entry(
        "Stripe Canker / Leaf Spot", "Fungal brown spots on tender leaves.",
        "Yellowing / Root Stress", "Poor soil drainage.",
        "Pale Surface Coating", "Surface fungi in dense shade."
    ),
    "Sesame (Til)": _build_entry(
        "Alternaria / Cercospora Leaf Spot", "Fungal dark brown spots on foliage.",
        "Yellowing / Phyllody or Water Stress", "Soggy soil or leafhopper stress.",
        "Powdery Mildew", "White dusty fungal growth on leaves."
    ),
    "Castor": _build_entry(
        "Cercospora / Alternaria Leaf Spot", "Fungal brown circular lesions.",
        "Yellowing / Nutrient Stress", "Low Nitrogen or waterlogging.",
        "Powdery Mildew", "White powdery patches in cool nights."
    ),
    "Safflower": _build_entry(
        "Alternaria Leaf Spot / Rust", "Fungal dark brown spots in humid weather.",
        "Yellowing / Wilt or Water Stress", "Poor drainage or soil-borne wilt.",
        "Powdery Mildew", "White fungal dust on leaves."
    ),
    "Flax (Linseed)": _build_entry(
        "Leaf Spot / Rust", "Fungal brown/rusty pustules on leaves.",
        "Yellowing / Wilt Stress", "Waterlogging or Fusarium wilt.",
        "Powdery Mildew", "White powdery coating on stems and leaves."
    ),
    "Jute": _build_entry(
        "Leaf Spot / Stem Rot Stress", "Fungal brown spots in warm, wet fields.",
        "Yellowing / Waterlogging", "Poor drainage or low Nitrogen.",
        "Powdery Mildew", "White fungal dust in dense stands."
    ),
    "Tobacco": _build_entry(
        "Brown Spot / Frogeye Leaf Spot", "Fungal brown circular spots with pale centers.",
        "Yellowing / Mosaic or N Stress", "Nutrient imbalance or viral stress.",
        "Powdery Mildew", "White dusty patches in shaded lower leaves."
    ),
    "Rubber": _build_entry(
        "Bird's Eye / Corynespora Leaf Spot", "Fungal dark brown spots causing leaf fall.",
        "Yellowing / Nutrient Deficiency", "Magnesium/Nitrogen shortage.",
        "Powdery Mildew", "White dusty fungal growth on young flushes."
    ),
    "Neem": _build_entry(
        "Leaf Spot / Blight", "Fungal brown spots during prolonged rain.",
        "Yellowing / Seasonal or Root Stress", "Overwatering or compacted soil.",
        "Powdery Mildew", "White powdery coating on tender leaves."
    ),
    "Aloe Vera": _build_entry(
        "Leaf Spot / Soft Rot", "Fungal brown/black sunken spots from excess moisture.",
        "Yellowing / Overwatering", "Soggy soil or poor pot drainage.",
        "White Scale / Mealybug", "Waxy white insect clusters at leaf base."
    ),
    "Tulsi (Holy Basil)": _build_entry(
        "Leaf Spot / Blight", "Fungal dark brown spots in high humidity.",
        "Yellowing / Overwatering or N Shortage", "Poor drainage or depleted potting mix.",
        "Powdery / Downy Mildew", "White dusty or pale fuzzy patches on leaves."
    ),
    "Marigold": _build_entry(
        "Alternaria Leaf Spot", "Fungal dark brown spots on lower leaves.",
        "Yellowing / Overwatering or Mites", "Soggy soil or spider mite feeding.",
        "Powdery Mildew", "White powdery fungal dust on leaves."
    ),
    "Hibiscus": _build_entry(
        "Leaf Spot / Blight", "Fungal dark spots with yellow halos.",
        "Yellowing / Iron Shortage or Pests", "Nutrient deficiency or overwatering.",
        "White Mealybug / Mildew", "Cottony white mealybugs or powdery mildew."
    ),
    "Jasmine": _build_entry(
        "Leaf Spot / Blight", "Fungal brown spots during monsoon.",
        "Yellowing / Iron Chlorosis", "Alkaline soil or poor drainage.",
        "Powdery Mildew", "White dusty coating on buds and leaves."
    )
    }