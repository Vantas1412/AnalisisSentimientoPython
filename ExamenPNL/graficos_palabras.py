import pandas as pd
from wordcloud import WordCloud
import matplotlib.pyplot as plt
from collections import Counter

# Leer dataset
df = pd.read_csv("carrera_informatica_sentimiento.csv")
df= df[pd.to_datetime(df["date"]) >= "2024-06-21"]
# Diccionario de emociones
mapa = {
    "joy": "alegría",
    "sadness": "tristeza",
    "anger": "enojo",
    "fear": "miedo",
    "surprise": "sorpresa",
    "disgust": "asco",
}

# Función para procesar tokens
def procesar_tokens(columna_tokens):
    all_tokens = []
    for t in columna_tokens:
        if isinstance(t, str):
            try:
                lista = eval(t)  # convierte string a lista si es necesario
            except:
                lista = t.split()
            all_tokens.extend(lista)
    return all_tokens

# Generar WordCloud por cada emoción
for emo_en, emo_es in mapa.items():
    df_emo = df[df["sentimiento"] == emo_es]  # filtrar por emoción en español
    tokens = procesar_tokens(df_emo["tokens"])
    
    if tokens:
        frecuencia = Counter(tokens)
        wordcloud = WordCloud(width=800, height=400, background_color="white",
                              colormap="tab10").generate_from_frequencies(frecuencia)
        
        plt.figure(figsize=(10,5))
        plt.imshow(wordcloud, interpolation="bilinear")
        plt.axis("off")
        plt.title(f"Palabras más usadas en {emo_es}", fontsize=16)
        plt.show()
    else:
        print(f"No hay datos para la emoción {emo_es}")
