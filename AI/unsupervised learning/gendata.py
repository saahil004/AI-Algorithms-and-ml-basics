import pandas as pd

data = {
    "CustomerID": list(range(1, 31)),
    "Gender": [
        "Male","Male","Female","Female","Female","Female","Female","Female","Male","Female",
        "Male","Female","Male","Male","Female","Female","Male","Male","Female","Male",
        "Female","Male","Female","Male","Female","Male","Female","Male","Female","Male"
    ],
    "Age": [
        19,21,20,23,31,22,35,23,64,30,
        67,35,58,24,37,22,35,20,52,35,
        40,28,36,50,27,48,33,45,60,32
    ],
    "Annual Income (k$)": [
        15,15,16,16,17,17,18,18,19,19,
        20,21,23,24,25,26,28,29,30,33,
        35,37,40,42,45,48,50,55,60,65
    ],
    "Spending Score (1-100)": [
        39,81,6,77,40,76,6,94,3,72,
        14,99,15,77,13,79,35,66,29,98,
        55,47,42,60,50,65,52,70,20,80
    ]
}

df = pd.DataFrame(data)
df.to_csv("kmeans.csv", index=False)
