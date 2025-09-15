import pandas as pd
import matplotlib.pyplot as plt

# Leer dataset
df = pd.read_csv("carrera_informatica_sentimiento.csv")
df= df[pd.to_datetime(df["date"]) >= "2024-06-21"]
# Convertir fecha a datetime
df["date"] = pd.to_datetime(df["date"])

# Extraer año y mes como string 'YYYY-MM'
df["year_month"] = df["date"].dt.to_period("M").astype(str)

# Diccionario de emociones
mapa = {
    "joy": "alegría",
    "sadness": "tristeza",
    "anger": "enojo",
    "fear": "miedo",
    "surprise": "sorpresa",
    "disgust": "asco",
}

# Crear un dataframe vacío para acumular los conteos
conteos = pd.DataFrame()

# Contar mensajes por mes y emoción
for emo_en, emo_es in mapa.items():
    df_emo = df[df["sentimiento"] == emo_es]
    conteo = df_emo.groupby("year_month").size().rename(emo_es)
    conteos = pd.concat([conteos, conteo], axis=1)

# Reemplazar NaN por 0
conteos = conteos.fillna(0)

# Ordenar por fecha
conteos = conteos.sort_index()

# Graficar
plt.figure(figsize=(12,6))
for emo in conteos.columns:
    plt.plot(conteos.index, conteos[emo], marker='o', label=emo)

plt.title("Cantidad de mensajes por mes y emoción", fontsize=16)
plt.xlabel("Mes-Año")
plt.ylabel("Cantidad de mensajes")
plt.xticks(rotation=45)
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
