# Phishing Website Detection using Machine Learning

A machine learning project built using **Python** and **Scikit-learn** to detect whether a website is **Phishing** or **Safe** based on various URL and website-related features.

## 📌 Project Overview

This project trains a machine learning model on a phishing website dataset containing features such as URL characteristics, domain information, HTTPS usage, DNS records, and other security-related attributes. The trained model predicts whether a given website is legitimate or a phishing website.

---

## ✨ Features

- Train a machine learning model using Scikit-learn
- Predict whether a website is **Phishing** or **Safe**
- Analyze URL and domain-based features
- Display model accuracy
- Display confusion matrix
- Display classification report
- Save the trained model for future predictions

---

## 🛠️ Technologies Used

- Python 3
- Pandas
- Scikit-learn
- Joblib

---

## 📂 Project Structure

```
phishing-website-detector/
│
├── dataset/
│   └── phishing.csv
│
├── models/
│   └── phishing_model.pkl
│
├── train_model.py
├── predict.py
├── requirements.txt
└── README.md
```

---

## 📊 Dataset Features

The dataset contains the following features:

- Domain
- Have_IP
- Have_At
- URL_Length
- URL_Depth
- Redirection
- https_Domain
- Tiny_URL
- Prefix/Suffix
- DNS_Record
- Web_Traffic
- Domain_Age
- Domain_End
- iFrame
- Mouse_Over
- Right_Click
- Web_Forwards
- Label

Where:

- **Label = 1** → Phishing Website
- **Label = 0** → Safe Website

---

## 🚀 Installation

Clone the repository

```bash
git clone https://github.com/AslamMd-17/phishing-website-detector.git
```

Move into the project folder

```bash
cd phishing-website-detector
```

Create a virtual environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### macOS/Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

Install the required packages

```bash
pip install -r requirements.txt
```

---

## ▶️ Train the Model

```bash
python train_model.py
```

The script will:

- Train the Random Forest model
- Evaluate its performance
- Display Accuracy
- Display Confusion Matrix
- Display Classification Report
- Save the trained model inside the `models/` folder

---

## 🔍 Predict a Website

Run:

```bash
python predict.py
```

Enter the requested feature values, and the model will predict whether the website is **Phishing** or **Safe**.

Example output:

```
⚠️ Website is PHISHING
```

or

```
✅ Website is SAFE
```

---

## 📈 Sample Evaluation

The training script displays:

- Accuracy Score
- Confusion Matrix
- Classification Report

These metrics help evaluate the performance of the machine learning model.

---

## 📚 Machine Learning Algorithm

This project uses the **Random Forest Classifier**, an ensemble learning algorithm that combines multiple decision trees to improve prediction accuracy and reduce overfitting.

---

## 🎯 Learning Outcomes

Through this project, I learned:

- Data preprocessing using Pandas
- Training machine learning models with Scikit-learn
- Model evaluation techniques
- Confusion Matrix interpretation
- Classification Report analysis
- Saving and loading trained models using Joblib

---

## 👨‍💻 Author

**Mohammad Aslam**

GitHub: https://github.com/AslamMd-17

---

## 📄 License

This project is developed for educational and internship purposes.