from transformers import pipeline
import pandas as pd
# Clasificador de sentimiento en español
def clasificar_sentimiento(oracion):
        resultado = clasificador(oracion)
        mapa_emociones = {
    "5 stars": "alegría",
    "4 stars": "alegría",
    "3 stars": "neutral",
    "2 stars": "tristeza",
    "1 star": "tristeza"
}
        emocion = mapa_emociones.get(resultado[0]['label'], 'neutral')
        return emocion
        
clasificador = pipeline("sentiment-analysis", model="nlptown/bert-base-multilingual-uncased-sentiment")

df=pd.read_csv("invierno.csv")

df["sentimiento"]=df["text"].apply(lambda x: clasificador(x)[0]['label'])

oracion = "odio mi vida"
resultado = clasificador(oracion)
print(resultado)
