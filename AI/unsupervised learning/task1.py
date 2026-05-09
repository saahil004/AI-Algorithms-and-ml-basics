import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler

df = pd.read_csv("kmeans.csv")

x = df.iloc[:, 1:-1].copy()

gen = {"Male": 1, "Female": 0}
x["Gender"] = x["Gender"].map(gen)

wcss_list = []
for i in range(1, 11):
    kmeans = KMeans(n_clusters=i, init='k-means++', random_state=42)
    kmeans.fit(x)
    wcss_list.append(kmeans.inertia_)

plt.plot(range(1, 11), wcss_list)
plt.title("Elbow Method (No Scaling)")
plt.xlabel("Number of Clusters")
plt.ylabel("WCSS")
plt.show()

kmeans1 = KMeans(n_clusters=5, init='k-means++', random_state=42)
y_pred_noscale = kmeans1.fit_predict(x)
print("Without Scaling:", y_pred_noscale)

age_col = x["Age"].copy()
x_to_scale = x.drop(columns=["Age"])

scaler = StandardScaler()
x_scaled = scaler.fit_transform(x_to_scale)

x_final = np.column_stack([age_col, x_scaled])

kmeans2 = KMeans(n_clusters=5, init='k-means++', random_state=42)
y_pred_scaled = kmeans2.fit_predict(x_final)
print("With Scaling (excl. Age):", y_pred_scaled)

df["Cluster_NoScale"] = y_pred_noscale
df["Cluster_Scaled"] = y_pred_scaled
print(df[["CustomerID", "Cluster_NoScale", "Cluster_Scaled"]].head(20))