import pandas as pd
import numpy as np

data = {
    "study_hours": [5, 3, 8, 2, 6, 4, 7, 1, 9, 5, 3, 8, 6, 2, 7, 4, 9, 1, 5, 6,
                    3, 8, 2, 7, 4, 6, 5, 9, 3, 8, 1, 7, 4, 6, 5, 2, 9, 3, 8, 6,
                    4, 7, 5, 2, 9, 3, 6, 8, 4, 7],

    "attendance":  [80, 60, 95, 50, 85, 70, 90, 40, 98, 75, 55, 92, 88, 45, 91, 65,
                    97, 35, 78, 83, 58, 94, 48, 89, 68, 84, 76, 99, 53, 93, 38, 87,
                    66, 82, 74, 47, 96, 57, 91, 81, 63, 88, 77, 44, 98, 52, 85, 95,
                    62, 90],

    "previous_grade": [70, 55, 88, 45, 75, 60, 85, 40, 95, 72, 50, 90, 80, 42, 87,
                       62, 93, 35, 74, 79, 52, 91, 44, 86, 65, 81, 73, 96, 49, 89,
                       37, 84, 63, 78, 71, 43, 94, 54, 88, 77, 60, 85, 74, 41, 97,
                       48, 82, 92, 59, 87],

    "participation": ["High", "Low", "High", "Low", "Medium", "Medium", "High", "Low",
                      "High", "Medium", "Low", "High", "High", "Low", "High", "Medium",
                      "High", "Low", "Medium", "High", "Low", "High", "Low", "High",
                      "Medium", "High", "Medium", "High", "Low", "High", "Low", "High",
                      "Medium", "High", "Medium", "Low", "High", "Low", "High", "High",
                      "Medium", "High", "Medium", "Low", "High", "Low", "High", "High",
                      "Medium", "High"],

    "internet_usage": [3, 6, 2, 8, 4, 5, 2, 9, 1, 4, 7, 2, 3, 8, 2, 5, 1, 10, 4, 3,
                       6, 2, 9, 2, 5, 3, 4, 1, 7, 2, 9, 2, 5, 3, 4, 8, 1, 6, 2, 3,
                       5, 2, 4, 8, 1, 7, 3, 2, 5, 2],

    "final_score":  [72, 52, 91, 41, 78, 63, 88, 35, 97, 74, 48, 93, 84, 40, 90, 64,
                     95, 30, 76, 82, 50, 94, 42, 88, 66, 83, 75, 98, 46, 92, 32, 86,
                     65, 80, 73, 39, 96, 51, 91, 79, 61, 87, 76, 38, 99, 47, 84, 94,
                     60, 89]
}

df = pd.DataFrame(data)

# missing values simulation
df.loc[2,  "attendance"]      = np.nan
df.loc[7,  "study_hours"]     = np.nan
df.loc[15, "previous_grade"]  = np.nan
df.loc[22, "attendance"]      = np.nan
df.loc[31, "study_hours"]     = np.nan
df.loc[40, "internet_usage"]  = np.nan
df.loc[45, "previous_grade"]  = np.nan
df.loc[48, "participation"]   = np.nan


df.to_csv("task1.csv", index=False)