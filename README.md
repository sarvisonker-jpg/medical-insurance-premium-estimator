#  Medical Insurance Premium Estimator

A machine learning-based web application that estimates medical insurance charges based on user-provided information such as age, sex, BMI, number of children, smoking status, and region.

##  Project Overview

This project uses machine learning to predict medical insurance charges from customer details.

The trained model is integrated with **Streamlit** to provide an interactive and user-friendly web application where users can enter their information and get an estimated insurance premium.

##  Features

* Enter customer age
* Select sex
* Enter BMI
* Enter number of children
* Select smoking status
* Select region
* Predict estimated medical insurance charges
* Simple and interactive Streamlit interface

##  Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* Joblib
* Streamlit
* Jupyter Notebook

##  Project Structure

```text
medical-insurance-premium-estimator/
│
├── app.py
├── medical_insurance_model.pkl
├── requirements.txt
├── Medical_Insurance_Premium_Estimator.ipynb
└── README.md
```

##  Machine Learning Model

The project uses a trained machine learning model to estimate medical insurance charges.

The trained model is saved as:

```text
medical_insurance_model.pkl
```

The Streamlit application loads this model and uses the entered customer information to generate a prediction.

##  How to Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/your-username/medical-insurance-premium-estimator.git
```

### 2. Open the project folder

```bash
cd medical-insurance-premium-estimator
```

### 3. Install the required libraries

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit application

```bash
streamlit run app.py
```

The application will open in your browser.

##  Input Features

The application uses the following inputs:

| Feature  | Description            |
| -------- | ---------------------- |
| Age      | Age of the customer    |
| Sex      | Gender of the customer |
| BMI      | Body Mass Index        |
| Children | Number of children     |
| Smoker   | Smoking status         |
| Region   | Residential region     |

##  Deployment

The application can be deployed using **Streamlit Community Cloud** directly from this GitHub repository.

## Project

**Medical Insurance Premium Estimator**

Developed as a machine learning project using Python and Streamlit.

