import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score
# from sklearn.datasets import load_diabetes
import matplotlib

dat = pd.read_csv("data.csv")
x = dat[["area", "bedrooms"]]
y = dat["price"]
xtrain, xtest, ytrain, ytest = train_test_split(x, y, test_size=0.2, random_state=42)

lr = LinearRegression()
lrmodel = lr.fit(xtrain, ytrain)

ans = lrmodel.predict(xtest)
print("Predictions:", ans)
print("For inputs:\n", xtest)

print("----------------R2 Score----------------")
r2 = r2_score(ytest, ans) * 100
print("Score = ", r2)
