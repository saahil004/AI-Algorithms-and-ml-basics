import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
import seaborn as sns

df = pd.read_csv("kmeans.csv")
df.head()

x = df.iloc[:, 1 : -1]

gen = {"Male" : 1, "Female" : 0}
x["Gender"] = x["Gender"].map(gen)

wcss_list = []

for i in range(1, 11):
    kmeans = KMeans(n_clusters=i, init='k-means++', random_state=42)
    kmeans.fit(x)
    wcss_list.append(kmeans.inertia_)

plt.plot(range(1, 11), wcss_list)
plt.title("The elbow method graph")
plt.xlabel("Number of clusters")
plt.ylabel("wcss_list")
plt.show()

scaler = StandardScaler()
x_scaled = scaler.fit_transform(x)

kmeans = KMeans(n_clusters=5, init='k-means++', random_state=42)
y_predict = kmeans.fit_predict(x_scaled)

# print(y_predict)
for i, j in enumerate(y_predict):
    print("Point ", i, " belongs to cluster ", j)


df_num = df.select_dtypes(['int64', 'float64'])
print(df_num)

plt.hist(df_num)
plt.title("hist")
plt.show()

corr = df_num.corr()

sns.heatmap(corr, annot=False, cmap='coolwarm')
plt.title("Heatmap hai bhai")
plt.show()