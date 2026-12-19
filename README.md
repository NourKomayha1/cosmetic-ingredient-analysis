# AI-Based Ingredient Analysis System for Evaluating Cosmetic Product Safety

## Overview

This project was developed as a Computer Science senior project at the Lebanese International University (LIU).

The system analyzes cosmetic product ingredients to identify potential benefits and concerns. Users can manually enter ingredient lists or upload images of product labels through an interactive Streamlit application.

The project combines Optical Character Recognition (OCR), rule-based ingredient analysis, and machine learning experimentation.

## Features

- Manual ingredient list input
- Product label image upload
- Automatic text extraction using Tesseract OCR
- Image preprocessing and OCR text correction
- Ingredient classification and explanations
- Weighted ingredient scoring
- Product quality and risk indicators
- Interactive and user-friendly interface

## Technologies Used

- Python 3.12.4
- Streamlit
- Pytesseract OCR
- Pillow
- Scikit-learn
- Pandas
- NumPy
- Matplotlib
- OpenCV
- Joblib
- Jupyter Notebook

## System Workflow

1. The user enters ingredients or uploads a product label image.
2. OCR extracts ingredient text from the uploaded image.
3. Text preprocessing removes noise and corrects common OCR errors.
4. Ingredients are compared against a predefined knowledge base.
5. A weighted scoring system generates product analysis results.
6. Results and ingredient explanations are displayed through Streamlit.

## Machine Learning Approach

During development, different machine learning approaches were explored:

- Logistic Regression
- Linear Support Vector Classification (LinearSVC)
- TF-IDF text vectorization
- Model performance evaluation using classification reports and confusion matrices

Due to inconsistencies observed in the machine learning predictions, the final Streamlit application uses a rule-based analysis approach to provide more interpretable and consistent results.

The machine learning experiments are preserved in the Jupyter Notebook.

## Project Structure

- `app.py` - Streamlit user interface
- `analyzer.py` - Ingredient analysis and OCR logic
- `model_training.ipynb` - Machine learning experiments
- `cosmetics.csv` - Original cosmetic dataset
- `synthetic_cosmetics_dataset_3000.csv` - Synthetic training dataset
- `sample_images/` - Sample product labels
- `requirements.txt` - Python dependencies
- `.gitignore` - Git exclusion rules

## Installation

### Prerequisites

- Python 3.12
- Git
- Tesseract OCR

Tesseract OCR must be installed separately from the Python dependencies.

If Tesseract is not available through the system PATH or its default Windows installation location, set the TESSERACT_CMD environment variable to the executable path.

### Setup

1. Clone the repository.
2. Navigate to the project directory.
3. Install the required dependencies:

```bash
pip install -r requirements.txt
```

### Running the Application

```bash
python -m streamlit run app.py
```

### Exploring the Machine Learning Notebook

Open `model_training.ipynb` using Jupyter Notebook or JupyterLab.

The notebook contains experimental training, evaluation, and OCR testing cells.

## Limitations

- OCR accuracy depends on image quality and lighting.
- Unrecognized ingredients may limit the analysis.
- Ingredient scores are based on a predefined knowledge base.
- The system does not account for exact ingredient concentrations or individual sensitivities.
- Machine learning experiments are not integrated into the final application.

## Future Improvements

- Expand and validate the ingredient knowledge base.
- Improve OCR accuracy.
- Improve machine learning dataset quality and model generalization.
- Add support for multilingual ingredient labels.

## Disclaimer

This project is an educational prototype. Its results are not scientifically validated safety assessments and should not replace professional medical, dermatological, or cosmetic safety advice.

## Author

Nour Komayha

Computer Science Graduate - Lebanese International University (LIU), 2026.
