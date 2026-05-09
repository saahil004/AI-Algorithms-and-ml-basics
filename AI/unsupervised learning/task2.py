import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt

df = pd.read_csv("students.csv")

x = df[["GPA", "study_hours", "attendance_rate"]].copy()

scaler = StandardScaler()
x_scaled = scaler.fit_transform(x)

wcss_list = []
for i in range(2, 7):
    kmeans = KMeans(n_clusters=i, init='k-means++', random_state=42)
    kmeans.fit(x_scaled)
    wcss_list.append(kmeans.inertia_)

plt.plot(range(2, 7), wcss_list, marker='o')
plt.title("Elbow Method (K = 2 to 6)")
plt.xlabel("Number of Clusters")
plt.ylabel("WCSS")
plt.show()

optimal_k = 3

kmeans = KMeans(n_clusters=optimal_k, init='k-means++', random_state=42)
df["Cluster"] = kmeans.fit_predict(x_scaled)

print(df[["student_id", "Cluster"]].to_string(index=False))

colors = ['red', 'blue', 'green', 'orange', 'purple']

for i in range(optimal_k):
    cluster_data = df[df["Cluster"] == i]
    plt.scatter(
        cluster_data["study_hours"],
        cluster_data["GPA"],
        c=colors[i],
        label=f"Cluster {i + 1}",
        s=60
    )

plt.title("Student Clusters based on Study Hours and GPA")
plt.xlabel("Study Hours (Weekly)")
plt.ylabel("GPA")
plt.legend()
plt.show()