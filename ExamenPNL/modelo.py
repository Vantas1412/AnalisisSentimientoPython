from pysentimiento import create_analyzer
import pandas as pd
# Crear analizador de emociones en español
analyzer = create_analyzer(task="emotion", lang="es")
# Leer CSV
df = pd.read_csv("chat_dataset.csv")
# Procesar en lote
resultados = analyzer.predict(df["text"].tolist())
# Mapeo emociones inglés → español
mapa = {
    "joy": "alegría",
    "sadness": "tristeza",
    "anger": "enojo",
    "fear": "miedo",
    "surprise": "sorpresa",
    "disgust": "asco",
}
# Guardar en el DataFrame
df["sentimiento"] = [mapa.get(r.output, "neutral") for r in resultados]
# Ver conteo de emociones
print(df["sentimiento"].value_counts())
# Guardar resultado
df.to_csv("carrera_informatica_sentimiento.csv", index=False, encoding="utf-8")