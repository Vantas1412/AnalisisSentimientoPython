import pandas as pd
import matplotlib.pyplot as plt

# Leer dataset
df = pd.read_csv("invierno_sentimiento.csv")

# Diccionario de emociones
mapa = {
    "joy": "alegría",
    "sadness": "tristeza",
    "anger": "enojo",
    "fear": "miedo",
    "surprise": "sorpresa",
    "disgust": "asco",
}

top_n = 5  # Número de senders a mostrar

# Iterar por cada emoción y crear gráfico
for emo_en, emo_es in mapa.items():
    df_emo = df[df["sentimiento"] == emo_es]
    
    if not df_emo.empty:
        # Contar mensajes por sender
        top_senders = df_emo["sender"].value_counts().head(top_n)
        
        # Graficar
        plt.figure(figsize=(8,5))
        top_senders.plot(kind='bar', color='skyblue')
        plt.title(f"Top {top_n} senders para '{emo_es}'", fontsize=14)
        plt.xlabel("Sender")
        plt.ylabel("Cantidad de mensajes")
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()
    else:
        print(f"No hay mensajes para la emoción '{emo_es}'")
