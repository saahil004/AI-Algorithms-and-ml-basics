from sklearn.linear_model import LinearRegression
import pandas as pd
import numpy as np
from sklearn.metrics import r2_score, root_mean_squared_error, mean_absolute_error
from sklearn.model_selection import train_test_split

df = pd.read_csv("task1.csv")

df["study_hours"] = df["study_hours"].fillna(df["study_hours"].mean())
df["attendance"] = df["attendance"].fillna(df["attendance"].mean())
df["previous_grade"] = df["previous_grade"].fillna(df["previous_grade"].mean())
df["participation"] = df["participation"].fillna(df["participation"].mode()[0])
df["internet_usage"] = df["internet_usage"].fillna(df["internet_usage"].mean())

part = {"Low" : 0, "Medium" : 1, "High" : 2}
df["participation"] = df["participation"].map(part)

x = df[["study_hours", "attendance", "previous_grade", "participation", "internet_usage"]]
y = df["final_score"]

xtrain, xtest, ytrain, ytest = train_test_split(x, y, test_size=0.2, random_state=42)

lr = LinearRegression()
model = lr.fit(xtrain, ytrain)

# test student
new_student = pd.DataFrame({
    "study_hours":    [10],
    "attendance":     [95],
    "previous_grade": [78],
    "participation":  [2],    # High = 2, Medium = 1, Low = 0
    "internet_usage": [1]
})

ans1 = model.predict(xtest)

ans = model.predict(new_student)
print("Final grade for new student: ", ans)

print("-------Model Metrics-------")
print("R2 score = ", r2_score(ytest, ans1) * 100, "%")
print("Root mean squared error = ", root_mean_squared_error(ytest, ans1))
print("Mean absolute error = ", mean_absolute_error(ytest, ans1))
