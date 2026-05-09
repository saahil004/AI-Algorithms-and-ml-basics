"""
TASK # 3s
The academic affairs department at FAST NUCES Karachi is looking to identify distinct groups of
students based on their academic engagement and performance. The department has access to
anonymized student data containing the attributes student_id, GPA, study_hours (average weekly
study hours), and attendance_rate (percentage of classes attended).
The goal is to group students into meaningful clusters that can help tailor academic support
programs, such as extra tutoring, mentoring sessions, or motivation workshops.
You are required to perform unsupervised learning using K-Means clustering on the student
dataset. Do following :
● Feature Selection and Scaling: Use the following features for clustering: GPA, study_hours,
and attendance_rate.
● Apply appropriate feature scaling before clustering.
● Determine Optimal Number of Clusters (K): Use the ELbow method to determine the optimal
number of clusters (K) in the range of 2 to 6.
● Perform Clustering: Apply K-Means using the optimal K and assign a cluster label to each
student.
● Visualization: Create a scatter plot to visualize the clusters using study_hours and GPA as the
axes.
● Color each point based on its cluster.
● Add an informative title and labels for clarity.
● Deliverables: Display the final dataset showing student IDs along with their assigned cluster.
● Present the scatter plot that illustrates the clustering result.
"""
import pandas as pd
import numpy as np
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt

df = pd.read_csv("students.csv")

x = df[["GPA", "study_hours", "attendance_rate"]]

scaler = StandardScaler()
x_scaled = scaler.fit_transform(x)

wcss = []

for i in range(2, 11):
    kmeans = KMeans(n_clusters=i, init="k-means++", random_state=42)
    kmeans.fit(x_scaled)
    wcss.append(kmeans.inertia_)

plt.title("WCSS list")
plt.xlabel("x")
plt.ylabel("wcss")
plt.plot(range(2, 11), wcss)
plt.show()

# best cluster seen from graph its 8

ans = kmeans.fit_predict(x_scaled)
plt.scatter(df["student_id"], ans);
plt.title("Clustering answers")
plt.xlabel("x values")
plt.ylabel("Cluster")
plt.show()