import numpy as np
import pandas as pd

np.random.seed(42)
n = 200

df = pd.DataFrame({
    "student_id": range(1, n + 1),
    "GPA": np.round(np.random.uniform(1.5, 4.0, n), 2),
    "study_hours": np.round(np.random.uniform(1, 40, n), 1),
    "attendance_rate": np.round(np.random.uniform(50, 100, n), 1)
})

df.to_csv("students.csv", index=False)
print(df.head())