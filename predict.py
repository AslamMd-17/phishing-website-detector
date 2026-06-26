import joblib
import pandas as pd

model = joblib.load("models/phishing_model.pkl")

print("Enter Website Features")

data = {}

data["Have_IP"] = int(input("Have IP (0/1): "))
data["Have_At"] = int(input("Have @ Symbol (0/1): "))
data["URL_Length"] = int(input("Long URL (0/1): "))
data["URL_Depth"] = int(input("URL Depth: "))
data["Redirection"] = int(input("Redirection (0/1): "))
data["https_Domain"] = int(input("HTTPS Domain (0/1): "))
data["Tiny_URL"] = int(input("Tiny URL (0/1): "))
data["Prefix/Suffix"] = int(input("Prefix/Suffix (0/1): "))
data["DNS_Record"] = int(input("DNS Record (0/1): "))
data["Web_Traffic"] = int(input("Web Traffic (0/1): "))
data["Domain_Age"] = int(input("Domain Age (0/1): "))
data["Domain_End"] = int(input("Domain End (0/1): "))
data["iFrame"] = int(input("iFrame (0/1): "))
data["Mouse_Over"] = int(input("Mouse Over (0/1): "))
data["Right_Click"] = int(input("Right Click Disabled (0/1): "))
data["Web_Forwards"] = int(input("Web Forwards (0/1): "))

df = pd.DataFrame([data])

prediction = model.predict(df)[0]

if prediction == 1:
    print("\n⚠️ Website is PHISHING")
else:
    print("\n✅ Website is SAFE")