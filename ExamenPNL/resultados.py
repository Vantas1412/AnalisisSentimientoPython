import pandas as pd

df1=pd.read_csv("carrera_informatica_sentimiento.csv")

df1= df1[pd.to_datetime(df1["date"]) >= "2024-06-21"]
df2=pd.read_csv("invierno_sentimiento.csv")

print("Conteo de emociones en carrera_informatica_sentimiento.csv")
print(df1["sentimiento"].value_counts())

print("\nConteo de emociones en invierno_sentimiento.csv")
print(df2["sentimiento"].value_counts())