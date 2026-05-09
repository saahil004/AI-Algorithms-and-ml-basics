import pandas as pd
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

df = pd.read_csv("task2.csv")

mar = {"Married" : 1, "Single" : 0}
df["MaritalStatus"] = df["MaritalStatus"].map(mar)

emp = {"Employed" : 2, "Self-employed" : 1, "Unemployed" : 0}
df["EmploymentStatus"] = df["EmploymentStatus"].map(emp)

# Numeric columns
df["Income"] = df["Income"].fillna(df["Income"].mean())
df["CreditScore"] = df["CreditScore"].fillna(df["CreditScore"].mean())
df["LoanAmount"] = df["LoanAmount"].fillna(df["LoanAmount"].mean())

# Categorical columns
df["EmploymentStatus"] = df["EmploymentStatus"].fillna(df["EmploymentStatus"].mode()[0])
df["MaritalStatus"] = df["MaritalStatus"].fillna(df["MaritalStatus"].mode()[0])

x = df[["Income", "EmploymentStatus", "CreditScore", "LoanAmount", "MaritalStatus"]]
y = df["LoanApproved"]

xtrain, xtest, ytrain, ytest = train_test_split(x, y, test_size=0.3, random_state=42)

dectree = DecisionTreeClassifier()
model = dectree.fit(xtrain, ytrain)

ans = model.predict(xtest)
print("Score of the tree: ", dectree.score(xtrain, ytrain))
print("----------Test data-----------")
print(xtest)
print("----------Prediction---------")
print(ans)

print("Accuracy: ", accuracy_score(ytest, ans))
print("Precision: ", precision_score(ytest, ans))
print("Recall: ", recall_score(ytest, ans))
print("F1 Score: ", f1_score(ytest, ans))