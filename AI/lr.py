from sklearn.linear_model import LinearRegression

import pandas as pd
from sklearn.metrics import r2_score, root_mean_squared_error, mean_absolute_error
from sklearn.model_selection import train_test_split

dat = pd.read_csv("lab10/data.csv")
x = dat[["area", "bedrooms"]]
y = dat["price"]

xtrain, xtest, ytrain, ytest = train_test_split(x, y, test_size=0.2, random_state=42)

lr = LinearRegression()
model = lr.fit(xtrain, ytrain)

ans = model.predict(xtest)
print("-------Answer------\n", ans)

print("--------Metrics------")
r2 = r2_score(ytest, ans)
rmse = root_mean_squared_error(ytest, ans)
rae = mean_absolute_error(ytest, ans)
print("R2 score = ", r2 * 100)
print("Root mean squared error = ", rmse)
print("Mean absolute error = ", rae)