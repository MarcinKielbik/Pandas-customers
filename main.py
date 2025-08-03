import pandas as pd

name = "klienci_dane.xlsx"

df = pd.read_excel(name)
# print(df[df['Wiek']>= 18][['Imię', 'Nazwisko']])
# print(df[df['Wiek']>= 18][['Imię', 'Nazwisko', 'Wiek']])

# df['Pełnoletni'] = df['Wiek'] >= 18
# print(df[['Imię', 'Nazwisko', 'Wiek', 'Pełnoletni']])

adult = df[df['Wiek'] >= 18]

for person in adult.itertuples(index=False):
    print(f"{person.Imię}  {person.Nazwisko}, {person.Wiek} lat.")
    # print(type(f"{person.Imię}  {person.Nazwisko}, {person.Wiek} lat."))
    
    
c