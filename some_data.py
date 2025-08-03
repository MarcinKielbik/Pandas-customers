import pandas as pd

df = pd.read_excel("klienci_dane.xlsx")

df["Pełnoletni"] = df["Wiek"] >= 18

new_data = df[['Imię', 'Nazwisko', 'Wiek']]
# new_data = df[['Imię', 'Nazwisko', 'Wiek', 'Pełnoletni']]

new_data.to_excel("wybrani_klienci.xlsx", index=False)

new_data.to_csv('wybrani_klienci.csv', index=False, encoding='utf-8')