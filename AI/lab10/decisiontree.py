import sklearn
# from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

iris = sklearn.datasets.load_iris()
x = iris.data
y = iris.target

xtrain, xtest, ytrain, ytest = train_test_split(x, y, test_size=0.2, random_state=42)

dectree = DecisionTreeClassifier()
model = dectree.fit(xtrain, ytrain)

ans = model.predict(xtest)
print("-------------Data------------")
print(xtest)
print("----------Prediction---------")
print(ans)
print("Accuracy score = ", accuracy_score(ytest, ans))
print("Training accuracy = ", dectree.score(xtrain, ytrain))
