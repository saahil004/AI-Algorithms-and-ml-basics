import pandas as pd
import numpy as np

loan_data = {
    "Income": [50000, 60000, 30000, 45000, 80000, 20000, 75000, 40000, 90000, 35000,
               62000, 28000, 71000, 48000, 52000, 33000, 85000, 47000, 39000, 67000],

    "EmploymentStatus": ["Employed", "Employed", "Unemployed", "Self-employed", "Employed",
                         "Unemployed", "Self-employed", "Employed", "Employed", "Unemployed",
                         "Self-employed", "Unemployed", "Employed", "Self-employed", "Employed",
                         "Unemployed", "Employed", "Self-employed", "Unemployed", "Employed"],

    "CreditScore": [720, 680, 550, 690, 800, 500, 710, 650, 820, 580,
                    700, 540, 730, 670, 600, 560, 790, 660, 590, 710],

    "LoanAmount": [20000, 25000, 15000, 18000, 30000, 10000, 22000, 20000, 35000, 12000,
                   21000, 14000, 26000, 19000, 23000, 13000, 32000, 17000, 16000, 24000],

    "MaritalStatus": ["Single", "Married", "Single", "Married", "Married",
                      "Single", "Married", "Single", "Married", "Single",
                      "Married", "Single", "Married", "Single", "Married",
                      "Single", "Married", "Single", "Single", "Married"],

    "LoanApproved": [1, 1, 0, 1, 1, 0, 1, 0, 1, 0,
                     1, 0, 1, 1, 0, 0, 1, 1, 0, 1]
}

df = pd.DataFrame(loan_data)

# making missing values in dataset
df.loc[3, "MaritalStatus"] = np.nan
df.loc[7, "CreditScore"] = np.nan
df.loc[4, "Income"] = np.nan


df.to_csv("task2.csv", index=False)
