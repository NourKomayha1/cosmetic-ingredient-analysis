import tempfile
import streamlit as st
from PIL import Image
from analyzer import *

st.set_page_config(
    page_title="Product Ingredient Analyzer",
    page_icon="🧴",
    layout="wide"
)

# -------------------------
# Custom CSS
# -------------------------
st.markdown("""
<style>
.main-title {
    font-size: 42px;
    font-weight: 800;
    text-align: center;
    margin-bottom: 10px;
}
.subtitle {
    text-align: center;
    font-size: 18px;
    color: #9ca3af;
    margin-bottom: 35px;
}
.card {
    padding: 22px;
    border-radius: 16px;
    background-color: #1f2937;
    margin-bottom: 20px;
}
.section-title {
    font-size: 24px;
    font-weight: 700;
    margin-top: 25px;
}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-title">🧴 Product Ingredient Analyzer</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="subtitle">Upload a product label or paste ingredients to analyze quality, risk level, and ingredient safety.</div>',
    unsafe_allow_html=True
)

# -------------------------
# Input Method
# -------------------------
st.markdown("### Choose Input Method")

input_method = st.radio(
    "Select how you want to enter ingredients:",
    ["Paste Ingredients", "Upload Product Image"],
    horizontal=True
)

ingredients_text = ""

if input_method == "Paste Ingredients":
    ingredients_text = st.text_area(
        "Paste product ingredients here:",
        height=180,
        placeholder="Example: water, glycerin, niacinamide, fragrance..."
    )

    analyze_clicked = st.button("🔍 Analyze Product", use_container_width=True)

elif input_method == "Upload Product Image":
    uploaded_image = st.file_uploader(
        "Upload an image of the ingredient label",
        type=["jpg", "jpeg", "png"]
    )

    analyze_clicked = False

    if uploaded_image is not None:
        image = Image.open(uploaded_image)

        col_img, col_info = st.columns([1, 1])

        with col_img:
            st.image(image, caption="Uploaded Image")

        with col_info:
            st.info(
                "For best OCR results, upload a clear, close, straight, well-lit image of the ingredients section."
            )

        analyze_clicked = st.button("📸 Analyze Image", use_container_width=True)

# -------------------------
# Analysis
# -------------------------
if analyze_clicked:

    if input_method == "Paste Ingredients":
        if ingredients_text.strip() == "":
            st.warning("Please enter ingredients before analyzing.")
            st.stop()

    else:
        with st.spinner("Extracting ingredients from image..."):
            with tempfile.NamedTemporaryFile(delete=False, suffix=".jpg") as tmp:
                image.save(tmp.name)
                image_path = tmp.name

            ingredients_text = prepare_ocr_ingredients(image_path)

        if ingredients_text.strip() == "":
            st.error("No readable ingredients were detected. Please upload a clearer image.")
            st.stop()

        with st.expander("View Extracted Ingredients"):
            st.write(ingredients_text)

    with st.spinner("Analyzing product ingredients..."):
        result = analyze_product_advanced_with_explanation(ingredients_text)
        matched_count = len(result.get("matched_ingredients", []))
        neutral_count = len(result.get("neutral_ingredients", []))
        
        if matched_count == 0 and neutral_count == 0:
            st.warning(
                "⚠️ No recognizable ingredients were detected. "
                "Please upload a clearer, closer, and well-lit image of the ingredients label."
            )
            st.stop()

    decision = get_final_decision(result)

    st.markdown("## 🧾 Product Analysis Result")

    if decision == "Good Product":
        st.success(f"✅ {decision}")
    elif decision == "Moderate Product":
        st.warning(f"⚠️ {decision}")
    else:
        st.error(f"❌ {decision}")

    col1, col2, col3 = st.columns(3)
    col1.metric("Quality Percentage", f"{result['quality_percentage']}%")
    col2.metric("Risk Level", result["risk_level"])
    col3.metric("Total Score", f"{result['total_score']} / 10")

    # -------------------------
    # Good and Bad Ingredients
    # -------------------------
    matched = result.get("matched_ingredients", [])
    
    good_items = [item for item in matched if item.get("score", 0) > 0]
    bad_items = [item for item in matched if item.get("score", 0) < 0]
    
    col_good, col_bad = st.columns(2)
    
    with col_good:
        st.markdown("## ✅ Good Ingredients")
    
        if good_items:
            for item in good_items:
                st.markdown(f"### {item.get('ingredient', 'N/A').title()}")
                st.write(f"**Category:** {item.get('category', 'N/A')}")
                st.write(item.get("explanation", "No explanation available"))
                st.markdown("---")
        else:
            st.info("No beneficial ingredients detected.")
    
    with col_bad:
        st.markdown("## ⚠️ Concern Ingredients")
    
        if bad_items:
            for item in bad_items:
                st.markdown(f"### {item.get('ingredient', 'N/A').title()}")
                st.write(f"**Category:** {item.get('category', 'N/A')}")
                st.write(item.get("explanation", "No explanation available"))
                st.markdown("---")
        else:
            st.success("No concerning ingredients detected.")
    # -------------------------
    # Neutral Ingredients
    # -------------------------
    st.markdown("## ⚪ Neutral Ingredients")
    
    neutral_items = result.get("neutral_ingredients", [])
    
    if neutral_items:
        st.write(", ".join(neutral_items))
    else:
        st.write("No neutral ingredients detected.")