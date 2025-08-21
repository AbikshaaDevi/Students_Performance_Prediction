# Students Performance Prediction

This repository contains a **Students Performance Prediction** project that leverages machine learning techniques to predict students' academic performance based on demographic, social, and educational factors.

## Project Overview
Student performance is influenced by multiple factors such as study habits, parental education, socio-economic conditions, and school environment.  
The goal of this project is to build predictive models that can help educators and policymakers identify students who may need additional support.  
By analyzing student-related data, this project provides insights into the key factors affecting academic outcomes and builds models for predicting performance levels.

## Features
- Data preprocessing and handling missing values
- Exploratory data analysis (EDA) and visualization of key factors
- Feature selection and engineering
- Model training using:
  - Logistic Regression
  - Decision Trees & Random Forest
  - Gradient Boosting (XGBoost, LightGBM)
- Model evaluation using accuracy, precision, recall, F1-score, and confusion matrix

## Tech Stack
- **Python**
- **Pandas, NumPy, Matplotlib, Seaborn**
- **Scikit-learn, XGBoost, LightGBM**
- **Jupyter Notebook**

## Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/AbikshaaDevi/Students_Performance_Prediction.git
   cd Students_Performance_Prediction
   ```
2. Create a virtual environment and activate it:
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```
3. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage
1. Run the Jupyter notebooks for EDA and model training:
   ```bash
   jupyter notebook
   ```
2. Adjust model hyperparameters to improve predictions.

## Dataset
- The dataset includes student demographic information, parental education, study habits, and academic test scores.  
- Possible source: [Students Performance Dataset (Kaggle)](https://www.kaggle.com/spscientist/students-performance-in-exams).

## Folder Structure
```
Students_Performance_Prediction/
│-- data/               # Raw and processed datasets
│-- notebooks/          # Jupyter notebooks for EDA and modeling
│-- models/             # Trained models (if any)
│-- requirements.txt    # Dependencies
│-- README.md           # Project documentation
```

## Future Improvements
- Incorporate deep learning techniques for improved predictions
- Deploy the model as a web app for interactive use
- Provide personalized recommendations for students based on predictions

## License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
