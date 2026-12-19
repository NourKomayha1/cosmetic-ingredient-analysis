#!/usr/bin/env python
# coding: utf-8


# In[22]:


# ============================================================
# LARGE WEIGHTED INGREDIENT KNOWLEDGE BASE
# ============================================================

ingredient_database = {
    
    # -------------------------
    # VERY BENEFICIAL INGREDIENTS
    # -------------------------
    "hyaluronic acid": {"score": 3, "category": "Hydrating"},
    "sodium hyaluronate": {"score": 3, "category": "Hydrating"},
    "glycerin": {"score": 3, "category": "Hydrating"},
    "niacinamide": {"score": 3, "category": "Brightening / Barrier Support"},
    "ceramide": {"score": 3, "category": "Skin Barrier"},
    "ceramides": {"score": 3, "category": "Skin Barrier"},
    "panthenol": {"score": 3, "category": "Soothing"},
    "allantoin": {"score": 3, "category": "Soothing"},
    "centella asiatica": {"score": 3, "category": "Soothing"},
    "madecassoside": {"score": 3, "category": "Soothing"},
    "squalane": {"score": 3, "category": "Moisturizing"},
    "cholesterol": {"score": 2, "category": "Skin Barrier"},
    "fatty acid": {"score": 2, "category": "Skin Barrier"},
    "beta glucan": {"score": 3, "category": "Soothing"},
    
    # -------------------------
    # ANTIOXIDANTS / VITAMINS
    # -------------------------
    "vitamin c": {"score": 3, "category": "Antioxidant"},
    "ascorbic acid": {"score": 3, "category": "Antioxidant"},
    "sodium ascorbyl phosphate": {"score": 2, "category": "Antioxidant"},
    "magnesium ascorbyl phosphate": {"score": 2, "category": "Antioxidant"},
    "tocopherol": {"score": 2, "category": "Antioxidant"},
    "vitamin e": {"score": 2, "category": "Antioxidant"},
    "green tea": {"score": 2, "category": "Antioxidant"},
    "camellia sinensis": {"score": 2, "category": "Antioxidant"},
    "resveratrol": {"score": 2, "category": "Antioxidant"},
    "ferulic acid": {"score": 2, "category": "Antioxidant"},
    "licorice extract": {"score": 2, "category": "Brightening"},
    "alpha arbutin": {"score": 2, "category": "Brightening"},
    "kojic acid": {"score": 2, "category": "Brightening"},
    
    # -------------------------
    # EXFOLIANTS / ACNE INGREDIENTS
    # -------------------------
    "salicylic acid": {"score": 2, "category": "Acne / Exfoliating"},
    "glycolic acid": {"score": 2, "category": "Exfoliating"},
    "lactic acid": {"score": 2, "category": "Exfoliating"},
    "mandelic acid": {"score": 2, "category": "Exfoliating"},
    "azelaic acid": {"score": 2, "category": "Acne / Brightening"},
    "benzoyl peroxide": {"score": 1, "category": "Acne Treatment"},
    
    # -------------------------
    # GOOD PLANT / OIL INGREDIENTS
    # -------------------------
    "aloe": {"score": 2, "category": "Soothing"},
    "aloe vera": {"score": 2, "category": "Soothing"},
    "jojoba oil": {"score": 2, "category": "Moisturizing"},
    "argan oil": {"score": 2, "category": "Moisturizing"},
    "rosehip oil": {"score": 2, "category": "Moisturizing"},
    "shea butter": {"score": 2, "category": "Moisturizing"},
    "oat extract": {"score": 2, "category": "Soothing"},
    "colloidal oatmeal": {"score": 3, "category": "Soothing"},
    "chamomile": {"score": 1, "category": "Soothing"},
    "bisabolol": {"score": 2, "category": "Soothing"},
    
    # -------------------------
    # PEPTIDES
    # -------------------------
    "peptide": {"score": 2, "category": "Anti-aging"},
    "copper peptide": {"score": 2, "category": "Anti-aging"},
    "palmitoyl tripeptide": {"score": 2, "category": "Anti-aging"},
    "acetyl hexapeptide": {"score": 2, "category": "Anti-aging"},
    
    # -------------------------
    # POSSIBLE IRRITANTS
    # -------------------------
    "fragrance": {"score": -2, "category": "Possible Irritant"},
    "parfum": {"score": -2, "category": "Possible Irritant"},
    "perfume": {"score": -2, "category": "Possible Irritant"},
    "limonene": {"score": -1, "category": "Fragrance Allergen"},
    "linalool": {"score": -1, "category": "Fragrance Allergen"},
    "citral": {"score": -1, "category": "Fragrance Allergen"},
    "geraniol": {"score": -1, "category": "Fragrance Allergen"},
    "eugenol": {"score": -1, "category": "Fragrance Allergen"},
    "citronellol": {"score": -1, "category": "Fragrance Allergen"},
    "menthol": {"score": -2, "category": "Irritant"},
    "peppermint oil": {"score": -2, "category": "Irritant"},
    "eucalyptus oil": {"score": -2, "category": "Irritant"},
    "camphor": {"score": -2, "category": "Irritant"},
    
    # -------------------------
    # HARSH ALCOHOLS
    # -------------------------
    "alcohol denat": {"score": -3, "category": "Drying Alcohol"},
    "denatured alcohol": {"score": -3, "category": "Drying Alcohol"},
    "ethanol": {"score": -2, "category": "Drying Alcohol"},
    "isopropyl alcohol": {"score": -2, "category": "Drying Alcohol"},
    "sd alcohol": {"score": -2, "category": "Drying Alcohol"},
    
    # -------------------------
    # SULFATES
    # -------------------------
    "sodium lauryl sulfate": {"score": -3, "category": "Harsh Cleanser"},
    "sodium laureth sulfate": {"score": -2, "category": "Harsh Cleanser"},
    "ammonium lauryl sulfate": {"score": -3, "category": "Harsh Cleanser"},
    "ammonium laureth sulfate": {"score": -2, "category": "Harsh Cleanser"},
    
    # -------------------------
    # PARABENS / PRESERVATIVES
    # -------------------------
    "methylparaben": {"score": -1, "category": "Controversial Preservative"},
    "propylparaben": {"score": -1, "category": "Controversial Preservative"},
    "butylparaben": {"score": -1, "category": "Controversial Preservative"},
    "ethylparaben": {"score": -1, "category": "Controversial Preservative"},
    "isobutylparaben": {"score": -1, "category": "Controversial Preservative"},
    "dmdm hydantoin": {"score": -3, "category": "Formaldehyde Releaser"},
    "imidazolidinyl urea": {"score": -3, "category": "Formaldehyde Releaser"},
    "diazolidinyl urea": {"score": -3, "category": "Formaldehyde Releaser"},
    "quaternium-15": {"score": -3, "category": "Formaldehyde Releaser"},
    "formaldehyde": {"score": -5, "category": "High Concern"},
    "triclosan": {"score": -4, "category": "High Concern"},
    "methylisothiazolinone": {"score": -3, "category": "Preservative Allergen"},
    "methylchloroisothiazolinone": {"score": -3, "category": "Preservative Allergen"},
    
    # -------------------------
    # SILICONES / OCCLUSIVES
    # Not always bad, but some users avoid them
    # -------------------------
    "dimethicone": {"score": -1, "category": "Silicone"},
    "cyclopentasiloxane": {"score": -1, "category": "Silicone"},
    "cyclohexasiloxane": {"score": -1, "category": "Silicone"},
    "amodimethicone": {"score": -1, "category": "Silicone"},
    "trimethicone": {"score": -1, "category": "Silicone"},
    
    # -------------------------
    # COMEDOGENIC / HEAVY INGREDIENTS
    # -------------------------
    "coconut oil": {"score": -2, "category": "May Clog Pores"},
    "isopropyl myristate": {"score": -3, "category": "May Clog Pores"},
    "isopropyl palmitate": {"score": -2, "category": "May Clog Pores"},
    "lanolin": {"score": -1, "category": "May Clog Pores"},
    "myristyl myristate": {"score": -2, "category": "May Clog Pores"},
    "wheat germ oil": {"score": -2, "category": "May Clog Pores"},
    
    # -------------------------
    # OTHER CONCERNING INGREDIENTS
    # -------------------------
    "phthalate": {"score": -4, "category": "High Concern"},
    "diethyl phthalate": {"score": -4, "category": "High Concern"},
    "toluene": {"score": -4, "category": "High Concern"},
    "hydroquinone": {"score": -3, "category": "Use With Caution"},
    "coal tar": {"score": -4, "category": "High Concern"},
    "resorcinol": {"score": -3, "category": "Use With Caution"},
    "benzalkonium chloride": {"score": -2, "category": "Irritant"},
}


# ### Adjusting Ingredient Risk Weights
# 
# After testing, the medium-risk product was classified too harshly. To make the scoring more realistic, mild irritants such as fragrance and silicones are given lower penalty weights.

# In[23]:


# Adjust mild-risk ingredients to avoid over-penalizing medium products

ingredient_database["fragrance"] = {
    "score": -1,
    "category": "Possible Irritant"
}

ingredient_database["parfum"] = {
    "score": -1,
    "category": "Possible Irritant"
}

ingredient_database["perfume"] = {
    "score": -1,
    "category": "Possible Irritant"
}

ingredient_database["dimethicone"] = {
    "score": 0,
    "category": "Silicone"
}




# In[26]:


# ============================================================
# INGREDIENT EXPLANATIONS DATABASE
# ============================================================

ingredient_explanations = {
    "fragrance": "May cause irritation or sensitivity for some users, especially sensitive skin.",
    "parfum": "Another name for fragrance; may trigger irritation or allergies.",
    "perfume": "May cause sensitivity or allergic reactions in some users.",

    "alcohol denat": "Can dry the skin and weaken the skin barrier if used often.",
    "denatured alcohol": "A drying alcohol that may irritate sensitive or dry skin.",
    "ethanol": "Can be drying when used in high amounts.",
    "isopropyl alcohol": "May dry and irritate the skin.",

    "sodium lauryl sulfate": "A strong cleansing agent that may strip natural oils.",
    "sodium laureth sulfate": "A cleansing agent that may irritate sensitive skin.",
    "ammonium lauryl sulfate": "Can be harsh and drying for some skin types.",

    "methylparaben": "A preservative that some users prefer to avoid.",
    "propylparaben": "A controversial preservative in cosmetic products.",
    "butylparaben": "A preservative that some users consider controversial.",
    "ethylparaben": "A preservative used to prevent microbial growth.",

    "formaldehyde": "High-concern ingredient and potential irritant.",
    "dmdm hydantoin": "A formaldehyde-releasing preservative that may irritate skin.",
    "imidazolidinyl urea": "A formaldehyde-releasing preservative.",
    "diazolidinyl urea": "A formaldehyde-releasing preservative.",
    "quaternium-15": "A formaldehyde-releasing preservative and possible allergen.",

    "triclosan": "A controversial antimicrobial ingredient.",
    "methylisothiazolinone": "A preservative that may cause allergic reactions.",
    "methylchloroisothiazolinone": "A preservative allergen for some users.",

    "dimethicone": "A silicone that creates a smooth layer; some users avoid it.",
    "cyclopentasiloxane": "A silicone used for texture; some users prefer silicone-free products.",
    "cyclohexasiloxane": "A silicone ingredient used for smooth texture.",

    "coconut oil": "Can clog pores for acne-prone skin.",
    "isopropyl myristate": "May clog pores and cause breakouts for some users.",
    "isopropyl palmitate": "Can be comedogenic for acne-prone skin.",
    "lanolin": "Can be heavy and may clog pores for some users.",

    "hyaluronic acid": "Helps attract and hold moisture in the skin.",
    "sodium hyaluronate": "A form of hyaluronic acid that helps hydrate skin.",
    "glycerin": "A strong humectant that helps keep skin hydrated.",
    "niacinamide": "Supports the skin barrier and can help with brightness and oil balance.",
    "ceramide": "Helps repair and support the skin barrier.",
    "panthenol": "Soothing and moisturizing ingredient.",
    "allantoin": "Helps soothe and calm the skin.",
    "centella asiatica": "Known for soothing and calming irritated skin.",
    "squalane": "Lightweight moisturizing ingredient.",
    "vitamin c": "Antioxidant that can help brighten the skin.",
    "ascorbic acid": "Active form of vitamin C; antioxidant and brightening ingredient.",
    "tocopherol": "Vitamin E; antioxidant that helps protect the skin.",
    "salicylic acid": "Helps exfoliate inside pores and is useful for acne-prone skin.",
    "glycolic acid": "Exfoliating acid that helps smooth skin texture.",
    "lactic acid": "Gentler exfoliating acid with hydrating properties.",
    "azelaic acid": "Can help with acne, redness, and uneven tone.",
}


# In[27]:


def analyze_product_advanced_with_explanation(ingredients_text):
    """
    Advanced analyzer with:
    - Weighted scoring
    - Ingredient categories
    - Explanations
    - Risk level
    - ML prediction
    """

    # Clean and split ingredients
    ingredients_text = ingredients_text.lower()
    ingredient_list = [item.strip() for item in ingredients_text.split(",") if item.strip() != ""]

    total_score = 0
    matched_ingredients = []
    unknown_ingredients = []

    # Loop through each ingredient
    for ingredient in ingredient_list:
        matched = False

        # Search inside ingredient database
        for key, info in ingredient_database.items():
            if ingredient == key or ingredient.startswith(key + " ") or ingredient.endswith(" " + key):
                total_score += info["score"]

                # Get explanation if available
                explanation = ingredient_explanations.get(
                    key,
                    "No explanation available yet."
                )

                matched_ingredients.append({
                    "ingredient": ingredient,
                    "matched_as": key,
                    "score": info["score"],
                    "category": info["category"],
                    "explanation": explanation
                })

                matched = True
                break

        # Save unknown ingredients
        if not matched:
            unknown_ingredients.append(ingredient)

    # Calculate quality percentage
    quality_percentage = 70 + (total_score * 5)
    quality_percentage = max(0, min(100, quality_percentage))

    # Decide risk level
    if quality_percentage >= 80:
        risk_level = "Low Risk"
    elif quality_percentage >= 50:
        risk_level = "Medium Risk"
    else:
        risk_level = "High Risk"

    # ML prediction
    ingredients_vector = vectorizer.transform([ingredients_text])
    prediction = model.predict(ingredients_vector)[0]
    ml_prediction = prediction

    # Return final report
    return {
        "ml_prediction": ml_prediction,
        "quality_percentage": round(quality_percentage, 2),
        "risk_level": risk_level,
        "total_score": total_score,
        "matched_ingredients": matched_ingredients,
        "unknown_ingredients": unknown_ingredients
    }



# In[29]:


def print_beautiful_report(result):
    """
    This function prints the product analysis result
    in a clean and readable format.
    """

    print("==============================================")
    print("              PRODUCT ANALYSIS REPORT")
    print("==============================================")

    print("\nSUMMARY")
    print("----------------------------------------------")
    print("ML Prediction:", result["ml_prediction"])
    print("Quality Percentage:", str(result["quality_percentage"]) + "%")
    print("Risk Level:", result["risk_level"])
    print("Total Score:", result["total_score"])

    print("\nDETECTED INGREDIENTS")
    print("----------------------------------------------")

    for item in result["matched_ingredients"]:
        print("Ingredient:", item["ingredient"])
        print("Category:", item["category"])
        print("Score:", item["score"])
        print("Explanation:", item["explanation"])
        print("----------------------------------------------")

    print("\nUNKNOWN INGREDIENTS")
    print("----------------------------------------------")

    if len(result["unknown_ingredients"]) > 0:
        for item in result["unknown_ingredients"]:
            print("-", item)
    else:
        print("No unknown ingredients.")

    print("\n==============================================")



# In[31]:


# Neutral ingredients are common ingredients that are not necessarily good or bad
neutral_ingredients = [
    "water",
    "aqua",
    "purified water",
    "deionized water",
    "caprylic capric triglyceride",
    "cetearyl alcohol",
    "cetyl alcohol",
    "stearyl alcohol",
    "xanthan gum",
    "carbomer",
    "sodium chloride",
    "citric acid",
    "disodium edta",
    "phenoxyethanol",
    "ethylhexylglycerin"
]


# In[32]:


def analyze_product_advanced_with_explanation(ingredients_text):
    """
    Advanced analyzer with weighted scoring, explanations,
    neutral ingredient detection, risk level, normalized score, and ML prediction.
    """

    # Clean and split ingredients
    ingredients_text = ingredients_text.lower()
    ingredient_list = [item.strip() for item in ingredients_text.split(",") if item.strip() != ""]

    total_score = 0
    matched_ingredients = []
    neutral_found = []
    unknown_ingredients = []

    for ingredient in ingredient_list:
        matched = False

        # Check weighted ingredient database
        for key, info in ingredient_database.items():
            if ingredient == key or ingredient.startswith(key + " ") or ingredient.endswith(" " + key):
                total_score += info["score"]

                explanation = ingredient_explanations.get(
                    key,
                    "No explanation available yet."
                )

                matched_ingredients.append({
                    "ingredient": ingredient,
                    "matched_as": key,
                    "score": info["score"],
                    "category": info["category"],
                    "explanation": explanation
                })

                matched = True
                break

        # Check neutral ingredients
        if not matched:
            for neutral in neutral_ingredients:
                if ingredient == neutral or ingredient.startswith(neutral + " ") or ingredient.endswith(" " + neutral):
                    neutral_found.append(ingredient)
                    matched = True
                    break

        # If not found anywhere
        if not matched:
            unknown_ingredients.append(ingredient)

    # -------------------------------
    # QUALITY CALCULATION
    # -------------------------------

    beneficial_count = 0
    harmful_count = 0
    neutral_count = len(neutral_found)

    for item in matched_ingredients:
        if item["score"] > 0:
            beneficial_count += 1
        elif item["score"] < 0:
            harmful_count += 1
        else:
            neutral_count += 1

    total_detected = beneficial_count + harmful_count + neutral_count

    if total_detected == 0:
        quality_percentage = 50
    else:
        quality_percentage = (
            60
            + (beneficial_count * 6)
            - (harmful_count * 8)
            + (neutral_count * 1)
        )

    quality_percentage = max(0, min(95, quality_percentage))

    # Normalize score to 0–10 scale
    normalized_score = round(quality_percentage / 10, 1)

    # Risk level
    if quality_percentage >= 80:
        risk_level = "Low Risk"
    elif quality_percentage >= 50:
        risk_level = "Medium Risk"
    else:
        risk_level = "High Risk"

    #  ML prediction
    # ingredients_vector = vectorizer.transform([ingredients_text])
    # prediction = model.predict(ingredients_vector)[0]
    ml_prediction = "Not Used in App"

    return {
        "ml_prediction": ml_prediction,
        "quality_percentage": round(quality_percentage, 2),
        "risk_level": risk_level,
        "total_score": round(normalized_score, 2),
        "matched_ingredients": matched_ingredients,
        "neutral_ingredients": neutral_found,
        "unknown_ingredients": unknown_ingredients
    }


# In[33]:


def print_beautiful_report(result):
    """
    Prints the product analysis result in a clean format.
    """

    print("==============================================")
    print("              PRODUCT ANALYSIS REPORT")
    print("==============================================")

    print("\nSUMMARY")
    print("----------------------------------------------")
    print("ML Prediction:", result["ml_prediction"])
    print("Quality Percentage:", str(result["quality_percentage"]) + "%")
    print("Risk Level:", result["risk_level"])
    print("Total Score:", result["total_score"])

    print("\nDETECTED ACTIVE / CONCERN INGREDIENTS")
    print("----------------------------------------------")

    if len(result["matched_ingredients"]) > 0:
        for item in result["matched_ingredients"]:
            print("Ingredient:", item["ingredient"])
            print("Category:", item["category"])
            print("Score:", item["score"])
            print("Explanation:", item["explanation"])
            print("----------------------------------------------")
    else:
        print("No active or concern ingredients detected.")

    print("\nNEUTRAL INGREDIENTS")
    print("----------------------------------------------")

    if len(result["neutral_ingredients"]) > 0:
        for item in result["neutral_ingredients"]:
            print("-", item)
    else:
        print("No neutral ingredients detected.")

    print("\nUNKNOWN INGREDIENTS")
    print("----------------------------------------------")

    if len(result["unknown_ingredients"]) > 0:
        for item in result["unknown_ingredients"]:
            print("-", item)
    else:
        print("No unknown ingredients.")

    print("\n==============================================")



# In[35]:


def generate_recommendations(result):
    """
    This function generates user-friendly recommendations
    based on the product analysis result.
    """

    recommendations = []

    # Recommendation based on risk level
    if result["risk_level"] == "Low Risk":
        recommendations.append("This product looks generally safe based on the detected ingredients.")
    elif result["risk_level"] == "Medium Risk":
        recommendations.append("This product contains some ingredients that may not be suitable for sensitive skin.")
    else:
        recommendations.append("This product contains several concerning ingredients. Consider avoiding it.")

    # Ingredient-specific recommendations
    for item in result["matched_ingredients"]:
        category = item["category"].lower()

        if "irritant" in category or "allergen" in category:
            recommendations.append("If you have sensitive skin, avoid products with fragrance or strong irritants.")

        if "drying alcohol" in category:
            recommendations.append("If your skin is dry or sensitive, avoid products with drying alcohols.")

        if "harsh cleanser" in category:
            recommendations.append("This product may be too harsh for daily use, especially on sensitive skin.")

        if "may clog pores" in category:
            recommendations.append("If you have acne-prone skin, be careful with pore-clogging ingredients.")

    # Remove duplicate recommendations
    recommendations = list(set(recommendations))

    return recommendations


# In[36]:


def print_final_report(result):
    """
    Prints a complete final report with:
    - Summary
    - Detected ingredients
    - Neutral ingredients
    - Unknown ingredients
    - Recommendations
    """

    recommendations = generate_recommendations(result)

    print("==============================================")
    print("              PRODUCT ANALYSIS REPORT")
    print("==============================================")

    print("\nSUMMARY")
    print("----------------------------------------------")
    print("ML Prediction:", result["ml_prediction"])
    print("Quality Percentage:", str(result["quality_percentage"]) + "%")
    print("Risk Level:", result["risk_level"])
    print("Total Score:", result["total_score"])

    print("\nDETECTED ACTIVE / CONCERN INGREDIENTS")
    print("----------------------------------------------")

    if len(result["matched_ingredients"]) > 0:
        for item in result["matched_ingredients"]:
            print("Ingredient:", item["ingredient"])
            print("Category:", item["category"])
            print("Score:", item["score"])
            print("Explanation:", item["explanation"])
            print("----------------------------------------------")
    else:
        print("No active or concern ingredients detected.")

    print("\nNEUTRAL INGREDIENTS")
    print("----------------------------------------------")

    if len(result["neutral_ingredients"]) > 0:
        for item in result["neutral_ingredients"]:
            print("-", item)
    else:
        print("No neutral ingredients detected.")

    print("\nUNKNOWN INGREDIENTS")
    print("----------------------------------------------")

    if len(result["unknown_ingredients"]) > 0:
        for item in result["unknown_ingredients"]:
            print("-", item)
    else:
        print("No unknown ingredients.")

    print("\nRECOMMENDATIONS")
    print("----------------------------------------------")

    if len(recommendations) > 0:
        for rec in recommendations:
            print("-", rec)
    else:
        print("No recommendations available.")

    print("\n==============================================")



# In[38]:


def save_report_to_txt(result, filename="product_analysis_report.txt"):
    """
    This function saves the final product analysis report
    into a text file.
    """

    recommendations = generate_recommendations(result)

    with open(filename, "w", encoding="utf-8") as file:
        file.write("==============================================\n")
        file.write("              PRODUCT ANALYSIS REPORT\n")
        file.write("==============================================\n\n")

        file.write("SUMMARY\n")
        file.write("----------------------------------------------\n")
        file.write("ML Prediction: " + result["ml_prediction"] + "\n")
        file.write("Quality Percentage: " + str(result["quality_percentage"]) + "%\n")
        file.write("Risk Level: " + result["risk_level"] + "\n")
        file.write("Total Score: " + str(result["total_score"]) + "\n\n")

        file.write("DETECTED ACTIVE / CONCERN INGREDIENTS\n")
        file.write("----------------------------------------------\n")

        if len(result["matched_ingredients"]) > 0:
            for item in result["matched_ingredients"]:
                file.write("Ingredient: " + item["ingredient"] + "\n")
                file.write("Category: " + item["category"] + "\n")
                file.write("Score: " + str(item["score"]) + "\n")
                file.write("Explanation: " + item["explanation"] + "\n")
                file.write("----------------------------------------------\n")
        else:
            file.write("No active or concern ingredients detected.\n")

        file.write("\nNEUTRAL INGREDIENTS\n")
        file.write("----------------------------------------------\n")

        if len(result["neutral_ingredients"]) > 0:
            for item in result["neutral_ingredients"]:
                file.write("- " + item + "\n")
        else:
            file.write("No neutral ingredients detected.\n")

        file.write("\nUNKNOWN INGREDIENTS\n")
        file.write("----------------------------------------------\n")

        if len(result["unknown_ingredients"]) > 0:
            for item in result["unknown_ingredients"]:
                file.write("- " + item + "\n")
        else:
            file.write("No unknown ingredients.\n")

        file.write("\nRECOMMENDATIONS\n")
        file.write("----------------------------------------------\n")

        if len(recommendations) > 0:
            for rec in recommendations:
                file.write("- " + rec + "\n")
        else:
            file.write("No recommendations available.\n")

    print("Report saved successfully ✅")






# In[44]:


# Import OCR libraries WITHOUT cv2
import pytesseract
from PIL import Image, ImageEnhance, ImageFilter

print("OCR libraries imported successfully ✅")


# In[45]:


# Set Tesseract path
import os
import shutil

tesseract_path = (
    os.environ.get("TESSERACT_CMD")
    or shutil.which("tesseract")
)

if not tesseract_path and os.name == "nt":
    windows_path = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

    if os.path.isfile(windows_path):
        tesseract_path = windows_path

if tesseract_path:
    pytesseract.pytesseract.tesseract_cmd = tesseract_path

# In[46]:


def extract_text_from_image(image_path):
    """
    Extract text from product ingredient image using PIL + Tesseract.
    No OpenCV needed.
    """

    # Open image
    image = Image.open(image_path)

    # Convert image to grayscale
    image = image.convert("L")

    # Increase contrast to make text clearer
    image = ImageEnhance.Contrast(image).enhance(2)

    # Sharpen image
    image = image.filter(ImageFilter.SHARPEN)

    # Extract text using OCR
    extracted_text = pytesseract.image_to_string(image)

    return extracted_text



# In[48]:


import pytesseract
import os
import shutil

tesseract_path = (
    os.environ.get("TESSERACT_CMD")
    or shutil.which("tesseract")
)

if not tesseract_path and os.name == "nt":
    windows_path = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

    if os.path.isfile(windows_path):
        tesseract_path = windows_path

if tesseract_path:
    pytesseract.pytesseract.tesseract_cmd = tesseract_path



# In[133]:


import re

def clean_ocr_text(raw_text):
    """
    Cleans OCR text while preserving ingredient separation.
    Symbols such as / and parentheses are converted into commas
    to prevent ingredients from merging together.
    """

    # Convert to lowercase
    text = raw_text.lower()

    # Replace line breaks with spaces
    text = text.replace("\n", " ")

    # Replace symbols that separate ingredient names with commas
    text = text.replace("/", ",")
    text = text.replace("(", "")
    text = text.replace(")", "")

    # Remove unwanted characters but keep letters, numbers, commas, spaces, and hyphens
    text = re.sub(r"[^a-z0-9,\-\s]", " ", text)

    # Replace multiple spaces with one space
    text = re.sub(r"\s+", " ", text)

    # Replace multiple commas with one comma
    text = re.sub(r",+", ",", text)

    # Remove spaces around commas
    text = re.sub(r"\s*,\s*", ", ", text)

    return text.strip()


# **Extract ingredients section**

# In[51]:


def extract_ingredients_section(text):
    """
    Tries to extract only the ingredients part from text.
    """

    # Look for keywords
    keywords = ["ingredients", "ingredient"]

    for word in keywords:
        if word in text:
            # Take everything after the keyword
            text = text.split(word, 1)[1]
            break

    return text



# **We will improve the extraction function so it stops when it reaches words that usually appear after ingredients, like storage, directions, warning, keep out of reach, etc.**

# In[53]:


def extract_ingredients_section(text):
    """
    Extracts only the ingredients section and removes extra label text
    like storage instructions, warnings, and directions.
    """

    # Words that usually start the ingredients section
    start_keywords = ["ingredients", "ingredient"]

    # Words that usually come AFTER ingredients on product labels
    stop_keywords = [
        "storage",
        "store below",
        "do not freeze",
        "keep out of reach",
        "directions",
        "direction",
        "warning",
        "warnings",
        "caution",
        "use",
        "how to use",
        "expiry",
        "expiration",
        "manufactured",
        "distributed",
        "batch",
        "ph could vary",
        "avoid contact"
    ]

    # Start after the word "ingredients"
    for word in start_keywords:
        if word in text:
            text = text.split(word, 1)[1]
            break

    # Stop when one of the stop keywords appears
    for stop_word in stop_keywords:
        if stop_word in text:
            text = text.split(stop_word, 1)[0]
            break

    # Clean extra spaces and commas
    text = text.strip(" ,.")

    return text


# In[58]:


# Common OCR correction dictionary
ocr_corrections = {
    "phenoxyethanoll": "phenoxyethanol",
    "steary alcohol": "stearyl alcohol",
    "joj esters": "jojoba esters",
    "bisabolo": "bisabolol",
    "palmitoyi": "palmitoyl",
    "caprylyi": "caprylyl",
    "phenoxyethano": "phenoxyethanol",
    "giycerin": "glycerin",
    "niacin amide": "niacinamide",
    "hyaluronicacid": "hyaluronic acid",
    "polysorbate20": "polysorbate 20",
    "ethylhexylglycerin": "ethylhexylglycerin"
}

def correct_ocr_mistakes(text):
    text = text.lower()
    
    for wrong, correct in ocr_corrections.items():
        text = text.replace(wrong, correct)

    return text


# **We will create a dictionary of common OCR mistakes, then automatically replace wrong words before analyzing the ingredients.**

# In[55]:


# Common OCR correction dictionary
ocr_corrections = {
    "steary alcohol": "stearyl alcohol",
    "cety alcohol": "cetyl alcohol",
    "phenoxyethano": "phenoxyethanol",
    "ethylhexylgly cerin": "ethylhexylglycerin",
    "ethylhexyl glycerin": "ethylhexylglycerin",
    "polysorbate ": "polysorbate",
    "aqua ": "aqua",
    "giycerin": "glycerin",
    "glycerine": "glycerin",
    "niacin amide": "niacinamide",
    "hyaluronicacid": "hyaluronic acid",
    "sodium hyaluron ate": "sodium hyaluronate",
    "pantheno": "panthenol",
    "allanto in": "allantoin",
    "fragranee": "fragrance",
    "parfurn": "parfum",
    "sodium laureth suifate": "sodium laureth sulfate",
    "sodium laury sulfate": "sodium lauryl sulfate"
}


# In[60]:


def correct_ocr_mistakes(text):
    """
    Corrects common OCR mistakes in extracted ingredient text.
    """

    for wrong, correct in ocr_corrections.items():
        text = text.replace(wrong, correct)

    return text






# **Model Evaluation Results**
# 
# The model achieved an accuracy of 86%. It shows strong performance in detecting both good and harmful products, with higher precision for class 0 and slightly lower performance for class 1.
# 
# The confusion matrix indicates that most predictions are correct, with a small number of misclassifications.

# **### Improving OCR Reliability**
# 
# In this step, we improve OCR reliability by enhancing the image before text extraction. The image is converted to grayscale, resized, sharpened, and processed with higher contrast to help Tesseract read the ingredient text more accurately.

# In[73]:


from PIL import Image, ImageEnhance, ImageFilter
import pytesseract

def extract_text_from_image_improved(image_path):
    """
    Improved OCR function using image preprocessing.
    This helps Tesseract read ingredient text more clearly.
    """

    # Open the image
    image = Image.open(image_path)

    # Convert image to grayscale
    image = image.convert("L")

    # Resize image to make small text easier to read
    width, height = image.size
    image = image.resize((width * 2, height * 2))

    # Increase contrast
    image = ImageEnhance.Contrast(image).enhance(2.5)

    # Sharpen text
    image = image.filter(ImageFilter.SHARPEN)

    # Extract text using Tesseract
    extracted_text = pytesseract.image_to_string(image)

    return extracted_text




# ### Refining Ingredient Detection and OCR Accuracy
# 
# After testing the OCR pipeline, some inaccuracies were observed in ingredient recognition and classification. To improve reliability, we refine the OCR correction rules and update the ingredient database to correctly classify ingredients and reduce misclassification.

# In[76]:


ocr_corrections.update({
    "phenoxyethanoll": "phenoxyethanol",
    "polysorbate ": "polysorbate",
    "oat kernel flour": "avena sativa oat kernel flour"
})


# In[77]:


ingredient_database.update({

    # FIX phenoxyethanol (neutral preservative)
    "phenoxyethanol": {"score": 0, "category": "Preservative"},

    # ADD oat ingredient (beneficial)
    "avena sativa oat kernel flour": {"score": 3, "category": "Soothing"},

    # ADD polysorbate (neutral)
    "polysorbate": {"score": 0, "category": "Emulsifier"},

    # FIX alcohol confusion (important)
    "cetyl alcohol": {"score": 0, "category": "Fatty Alcohol (Safe)"},
    "stearyl alcohol": {"score": 0, "category": "Fatty Alcohol (Safe)"}
})


# In[78]:


harmful_alcohols = [
    "alcohol denat",
    "denatured alcohol",
    "ethanol",
    "isopropyl alcohol"
]




# ### Fixing Report Consistency
# 
# In this step, we improve the final report by fixing OCR correction errors and resolving conflicts between the machine learning prediction and the rule-based risk score. The final decision is based mainly on the rule-based ingredient analysis because it provides clearer explanations for each detected ingredient.

# In[80]:


# Fix OCR correction rules
ocr_corrections.update({
    "phenoxyethanoll": "phenoxyethanol",
    "steary alcohol": "stearyl alcohol"
})

# Remove bad correction if it caused duplication
if "oat kernel flour" in ocr_corrections:
    del ocr_corrections["oat kernel flour"]


# In[81]:


ingredient_explanations.update({
    "phenoxyethanol": "A common preservative used in cosmetics. It is generally considered neutral in small amounts.",
    "cetyl alcohol": "A fatty alcohol used as a thickener and moisturizer. It is not the same as drying alcohol.",
    "stearyl alcohol": "A fatty alcohol used to soften and thicken products. It is generally considered safe.",
    "avena sativa oat kernel flour": "Oat-derived ingredient that helps soothe and calm sensitive skin.",
    "polysorbate": "An emulsifier that helps mix oil and water ingredients.",
    "ethylhexylglycerin": "A preservative booster and skin-conditioning ingredient."
})


# In[82]:


def get_final_decision(result):
    """
    Creates a consistent final decision based mainly on the rule-based risk level.
    This avoids contradiction between ML prediction and quality percentage.
    """

    if result["risk_level"] == "Low Risk":
        return "Good Product"
    elif result["risk_level"] == "Medium Risk":
        return "Moderate Product"
    else:
        return "Bad Product"


# In[83]:


def print_final_report(result):
    """
    Prints the final product report with a consistent final decision.
    This version safely handles missing keys to avoid errors.
    """

    recommendations = generate_recommendations(result)
    final_decision = get_final_decision(result)

    print("==============================================")
    print("              PRODUCT ANALYSIS REPORT")
    print("==============================================")

    print("\nSUMMARY")
    print("----------------------------------------------")
    print("Final Decision:", final_decision)
    print("ML Prediction:", result.get("ml_prediction", "N/A"))
    print("Quality Percentage:", str(result.get("quality_percentage", "N/A")) + "%")
    print("Risk Level:", result.get("risk_level", "N/A"))
    score = result.get("total_score", "N/A")
    print("Total Score:", f"{score} / 10")

    print("\nDETECTED ACTIVE / CONCERN INGREDIENTS")
    print("----------------------------------------------")

    matched_items = result.get("matched_ingredients", [])

    if len(matched_items) > 0:
        for item in matched_items:
            print("Ingredient:", item.get("ingredient", "N/A"))
            print("Category:", item.get("category", "N/A"))
            print("Score:", item.get("score", "N/A"))
            print("Explanation:", item.get("explanation", "No explanation available"))
            print("----------------------------------------------")
    else:
        print("No active or concern ingredients detected.")

    print("\nNEUTRAL INGREDIENTS")
    print("----------------------------------------------")

    neutral_items = result.get("neutral_ingredients", [])

    if len(neutral_items) > 0:
        for item in neutral_items:
            print("-", item)
    else:
        print("No neutral ingredients detected.")

    print("\nUNKNOWN INGREDIENTS")
    print("----------------------------------------------")

    unknown_items = result.get("unknown_ingredients", [])

    if len(unknown_items) > 0:
        for item in unknown_items:
            print("-", item)
    else:
        print("No unknown ingredients.")

    print("\nRECOMMENDATIONS")
    print("----------------------------------------------")

    if len(recommendations) > 0:
        for rec in recommendations:
            print("-", rec)
    else:
        print("No recommendations available.")

    print("\n==============================================")



# ### Fixing Ingredient Matching Logic
# 
# In this step, we improve the ingredient matching logic to prevent incorrect partial matches. This avoids classifying ingredients incorrectly when one ingredient name contains another word, such as detecting "ethanol" inside "phenoxyethanol".

# In[87]:


ingredient_database["phenoxyethanol"] = {
    "score": 0,
    "category": "Preservative"
}

ingredient_explanations["phenoxyethanol"] = (
    "A common preservative used in cosmetics. It is generally considered neutral in small amounts."
)


# ### Improving Quality Percentage Calculation
# 
# In this step, the quality percentage formula is improved to make the result more realistic. Instead of allowing positive ingredients to quickly increase the score to 100%, the new formula considers the number of beneficial, harmful, and neutral ingredients separately.


# ### Scoring Adjustment Result
# 
# After adjusting the scoring weights, medium-risk products are classified more realistically. Mild ingredients such as fragrance and silicones no longer cause the product to be classified as high risk unless stronger harmful ingredients are also present.

# ### Fixing ML and Final Decision Mismatch
# 
# The mismatch happened because the machine learning model was trained using older labels, while the final decision now uses the improved rule-based scoring system. To fix this, new labels are generated from the final rule-based logic, and the ML model is retrained using these updated labels.

# In[92]:


def create_rule_based_label(ingredients_text):
    """
    Creates a label using the final rule-based scoring logic only.
    This label will be used to retrain the ML model.
    """

    # Analyze product using the final analyzer
    result = analyze_product_advanced_with_explanation(ingredients_text)

    # Use the final rule-based decision
    final_decision = get_final_decision(result)

    return final_decision




# Add missing ingredients to database

# In[107]:


ingredient_database.update({

    "persea gratissima avocado oil": {"score": 2, "category": "Moisturizing"},
    "avocado oil": {"score": 2, "category": "Moisturizing"},

    "vitis vinifera": {"score": 2, "category": "Antioxidant"},
    "grape extract": {"score": 2, "category": "Antioxidant"},

    "pyrus malus": {"score": 1, "category": "Fruit Extract"},
    "apple extract": {"score": 1, "category": "Fruit Extract"},

    "rubus idaeus": {"score": 1, "category": "Fruit Extract"},
    "raspberry extract": {"score": 1, "category": "Fruit Extract"},

    "rose extract": {"score": 1, "category": "Soothing"},

    "boswellia serrata": {"score": 2, "category": "Soothing"},
    "cucumber extract": {"score": 2, "category": "Soothing"},

    "lavender extract": {"score": 1, "category": "Soothing"},
    "sandalwood extract": {"score": 1, "category": "Soothing"},

    "hydrolyzed rice protein": {"score": 2, "category": "Skin Conditioning"}
})



# ### Final OCR Post-Processing
# 
# After OCR extraction, extra correction steps are applied to fix common OCR mistakes, separate merged words, and reduce unknown ingredients before sending the text to the analyzer.

# In[109]:


def prepare_ocr_ingredients(image_path):
    """
    Full OCR pipeline:
    1. Extract text from image
    2. Clean OCR text
    3. Extract ingredients section
    4. Apply OCR corrections
    """

    raw_text = extract_text_from_image_improved(image_path)
    clean_text = clean_ocr_text(raw_text)
    ingredients_text = extract_ingredients_section(clean_text)

    # Force lowercase
    ingredients_text = ingredients_text.lower()

    # Fix merged OCR words
    ingredients_text = ingredients_text.replace("wateraquaeau", "water, aqua, eau")
    ingredients_text = ingredients_text.replace("water aqua eau", "water, aqua, eau")

    # Fix common OCR mistakes
    ingredients_text = ingredients_text.replace("phenoxyethanoll", "phenoxyethanol")
    ingredients_text = ingredients_text.replace("phenoxyethano", "phenoxyethanol")
    ingredients_text = ingredients_text.replace("joj esters", "jojoba esters")
    ingredients_text = ingredients_text.replace("bisabolo", "bisabolol")
    ingredients_text = ingredients_text.replace("palmitoyi", "palmitoyl")
    ingredients_text = ingredients_text.replace("caprylyi", "caprylyl")
    ingredients_text = ingredients_text.replace("pea gratissima", "persea gratissima")
    ingredients_text = ingredients_text.replace("lavandula lavender flowerleafstem", "lavender extract")
    ingredients_text = ingredients_text.replace("album sandalwood wood", "sandalwood extract")
    ingredients_text = ingredients_text.replace("phenoxyethanoll", "phenoxyethanol")
    ingredients_text = ingredients_text.replace("polysorbate20", "polysorbate 20")

    # Apply your correction dictionary too
    ingredients_text = correct_ocr_mistakes(ingredients_text)

    return ingredients_text




# In[114]:


neutral_ingredients.extend([
    "water",
    "aqua",
    "eau",
    "jojoba esters",
    "sodium hydroxide",
    "sodium benzoate",
    "ceteareth",
    "dextran",
    "hydroxyacetophenone",
    "hexanediol",
    "hydrogenated vegetable oil",
    "polysorbate 20",
    "ethylhexylglycerin",
    "lauryl glucoside",
    "propylene glycol"
])






# ### Improving Ingredient Separation
# 
# OCR sometimes removes commas between ingredients, causing multiple ingredients to merge together. Additional preprocessing is applied to improve separation before analysis.

# In[122]:


def fix_ingredient_separation(text):
    """
    Improves ingredient separation by fixing missing commas.
    """

    # Add comma before known ingredient patterns
    keywords = [
        "ceramide", "allantoin", "tocopherol", "niacinamide",
        "extract", "oil", "acid", "protein", "glycol",
        "alcohol", "benzoate", "chloride"
    ]

    for word in keywords:
        text = text.replace(" " + word, ", " + word)

    # Fix special OCR merges
    text = text.replace("capryliccapric", "caprylic/capric")
    text = text.replace("ceramide ap ceramide eop", "ceramide ap, ceramide eop")
    text = text.replace("protein allantoin", "protein, allantoin")
    text = text.replace("extract tocopherol", "extract, tocopherol")

    return text



# In[128]:


def analyze_image_product(image_path):
    """
    Full image analysis pipeline with OCR validation.
    If OCR fails, it gives a warning instead of producing a wrong report.
    """

    raw_text = extract_text_from_image_improved(image_path)

    if raw_text.strip() == "":
        print("⚠️ OCR Warning:")
        print("No readable text was detected in the image.")
        print("Please upload a clearer image where the ingredients are straight, close, and well-lit.")
        return None

    clean_text = clean_ocr_text(raw_text)
    ingredients_text = extract_ingredients_section(clean_text)
    ingredients_text = correct_ocr_mistakes(ingredients_text)

    if ingredients_text.strip() == "":
        print("⚠️ Ingredient Extraction Warning:")
        print("Ingredients could not be extracted clearly.")
        print("Please take a closer and clearer photo of the ingredients section.")
        return None

    print("RAW OCR TEXT:")
    print(raw_text)

    print("\nFINAL INGREDIENTS TEXT:")
    print(ingredients_text)

    result = analyze_product_advanced_with_explanation(ingredients_text)
    print_final_report(result)

    return result











