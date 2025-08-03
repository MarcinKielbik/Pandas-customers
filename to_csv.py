import pandas as pd

df = pd.read_excel("klienci_dane.xlsx")
# print(df)
df.to_csv("klienci_dane.csv", index=False, encoding="utf-8")