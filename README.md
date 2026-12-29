# College Placement Prediction System

## Project Overview

The College Placement Prediction System is a Machine Learning-based web application that predicts whether a student is likely to get placed based on their academic performance and other relevant factors.

The application uses **Logistic Regression** to predict placement outcomes and provides an interactive interface developed using Streamlit.

## Objectives

- Predict student placement outcomes using Machine Learning.
- Analyze academic performance and other placement-related factors.
- Compare different classification algorithms.
- Provide an easy-to-use web interface for placement prediction.

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Joblib
- Matplotlib / Streamlit Charts

## Dataset Information

The project uses a student placement dataset containing:

- **Total Records:** 215
- **Input Features:** 11
- **Target Variable:** `status`

The target variable has two possible outcomes:
- Placed
- Not Placed

### Input Features

1. SSC Percentage
2. SSC Board
3. HSC Percentage
4. HSC Board
5. HSC Stream
6. Degree Percentage
7. Degree Type
8. Work Experience
9. Employability Test Percentage
10. MBA Specialisation
11. MBA Percentage

The `salary` column is excluded from prediction because it is only available for placed students and could cause data leakage.

## Machine Learning Approach

The following steps were performed:

1. Data loading and exploration
2. Data preprocessing
3. Handling missing values
4. Encoding categorical features
5. Feature scaling
6. Splitting the dataset into training and testing sets (80:20)
7. Comparing Logistic Regression and Random Forest
8. Applying 5-fold cross-validation
9. Selecting Logistic Regression based on the cross-validation F1-score
10. Evaluating the selected model

## Model Performance

The selected Logistic Regression model achieved the following results:

| Evaluation Metric | Score |
|---|---:|
| Mean Cross-Validation F1-Score | 86.55% |
| Test Accuracy | 86.05% |
| Test Precision (Placed) | 92.86% |
| Test Recall (Placed) | 86.67% |
| Test F1-Score (Placed) | 89.66% |

## Application Features

- User-friendly Streamlit interface
- Student academic information input form
- Machine Learning-based placement prediction
- Placed and Not Placed probability display
- Prediction probability chart
- Student input details display

## Project Structure

```text
College-Placement-Prediction/
│
├── app.py
├── requirements.txt
├── README.md
│
├── models/
│   └── placement_prediction_model.pkl
│
└── College_Placement_Prediction.ipynb
```

## Installation and Execution

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/College-Placement-Prediction.git
```

### 2. Navigate to the Project Folder

```bash
cd College-Placement-Prediction
```

### 3. Install Required Libraries

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit Application

```bash
streamlit run app.py
```

The application will open in your browser.

## Live Application

[Click here to access the College Placement Prediction System](https://college-placement-prediction-system.streamlit.app/)

## Future Improvements

- Add more student records for better model generalization.
- Explore additional relevant placement-related features.
- Improve model performance using further evaluation and experimentation.
- Enhance the user interface and visualizations.

## Author

**Khushi RAna**

Computer Engineering Student

---

*This project was developed as a Machine Learning application to demonstrate student placement prediction using Python and Scikit-learn.*
