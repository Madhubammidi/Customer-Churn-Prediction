# Customer Churn Prediction using Logistic Regression

## Project Overview

Customer Churn Prediction is a supervised machine learning project that predicts whether a customer is likely to leave a company based on customer information. The project uses the **Logistic Regression** algorithm to classify customers as either **Churn** or **Not Churn**.

A **Streamlit web application** is included, allowing users to enter customer details and instantly predict whether the customer is likely to churn.

---

## Objective

The objective of this project is to help businesses identify customers who are at risk of leaving so they can take proactive retention measures.

---

## Dataset

**Dataset:** Customer Churn Dataset

**Features Used:**

- Age
- Gender
- Tenure
- Monthly Charges

**Target Variable:**

- Churn (0 = Stay, 1 = Churn)

---

## Technologies Used

- Python
- NumPy
- Pandas
- Scikit-learn
- Joblib
- Streamlit

---

## Machine Learning Algorithm

- Logistic Regression

---

## Model Performance

- **Accuracy:** **87.5%**

---

## Project Workflow

1. Load the dataset.
2. Perform data preprocessing.
3. Encode categorical features.
4. Split the dataset into training and testing sets.
5. Scale the input features.
6. Train the Logistic Regression model.
7. Evaluate the model using accuracy score.
8. Save the trained model and scaler using Joblib.
9. Build a Streamlit application for predictions.

---

## Streamlit Application

The application allows users to:

- Enter customer details
- Predict whether the customer will churn
- Display the prediction result instantly

---

## Project Structure

```text
Customer_Churn_Prediction/
│── app.py
│── notebook.ipynb
│── customer_churn_data.csv
│── model.pkl
│── scaler.pkl
│── requirements.txt
│── README.md
│
└── images/
    ├── home.png
    └── prediction.png
```

---

## How to Run the Project

1. Clone the repository.

2. Install the required libraries.

```bash
pip install -r requirements.txt
```

3. Run the Streamlit application.

```bash
streamlit run app.py
```

---

## Application Preview

### Home Page

![Home Page](images/home.png)

### Prediction Result

![Prediction Result](images/prediction.png)

---

## Future Improvements

- Improve model performance using advanced machine learning algorithms.
- Deploy the application using Streamlit Cloud.
- Add more customer features for better predictions.
- Display prediction probabilities and confidence scores.

---

## Author

**Madhu Bammidi**

Aspiring Data Analyst | Machine Learning Enthusiast

---

⭐ If you found this project useful, consider giving it a star on GitHub!