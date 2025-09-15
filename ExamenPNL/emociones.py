import nltk
import re
import spacy
from nltk.corpus import wordnet as wn

# nltk.download('omw-1.4')

# Cargar modelo español
nlp = spacy.load("es_core_news_sm")

# Diccionario base
emociones = {
    "alegría": ["feliz", "contento", "alegre", "satisfacer", "emocionar", "entusiasmar", "divertir", "jubilo", "emocionado", "gustar"],
    "tristeza": ["triste", "deprimir", "melancolico", "desanimar", "abatir", "infeliz", "nostalgico", "desdicha"],
    "enojo": ["enojar", "frustrar", "molestar", "irritar", "furioso", "rabia", "odiar", "resentir"],
    "miedo": ["miedo", "temor", "asustar", "inseguro", "preocupar", "nervioso", "alarmar", "ansioso"],
    "sorpresa": ["sorprender", "asombrar"],
    "asco": ["asco", "repugnante", "desagradable", "desagrado", "repulsivo", "despreciar", "detestar", "rechazar", "abominable", "nauseabundo"]
}

# ---- Funciones auxiliares ----
def limpiar_texto(texto):
    texto = texto.lower()
    texto = re.sub(r"https?://\S+|www\.\S+", "", texto)
    texto = re.sub(r"#\S+", "", texto)
    texto = re.sub(r"[^a-záéíóúñ\s]", " ", texto)
    texto = re.sub(r"\s+", " ", texto).strip()
    return texto

def lematizar(texto):
    texto_limpio = limpiar_texto(texto)
    doc = nlp(texto_limpio)
    lemas = [token.lemma_ for token in doc if not token.is_punct and not token.is_space]
    return lemas

def obtener_sinonimos(palabra):
    sinonimos = set()
    for syn in wn.synsets(palabra, lang='spa'):
        for lemma in syn.lemmas('spa'):
            if "_" not in lemma.name():
                sinonimos.add(limpiar_texto(lemma.name()))
    return sinonimos

# ---- Expandir diccionario de emociones ----
emociones_completas = {}
for emocion, palabras in emociones.items():
    palabras_expand = set()
    for palabra in palabras:
        sinonimos = obtener_sinonimos(palabra)
        sinonimos.add(palabra)
        for s in sinonimos:
            lemas = lematizar(s)
            palabras_expand.update(lemas)
    emociones_completas[emocion] = palabras_expand

# ---- Clasificación de sentimiento ----
def clasificar_sentimiento(oracion):
    lemas_oracion = oracion
    conteo = {emocion: 0 for emocion in emociones_completas}

    for lema in lemas_oracion:
        for emocion, palabras in emociones_completas.items():
            if lema in palabras:
                conteo[emocion] += 1

    # Escoger la emoción con más coincidencias
    emocion_predominante = max(conteo, key=conteo.get)
    if conteo[emocion_predominante] == 0:
        return "Neutro", conteo
    return emocion_predominante, conteo

# ---- Ejemplo ----
texto = "Estoy muy feliz y emocionado porque aprobé el examen"
emocion, detalle = clasificar_sentimiento(lematizar(texto))
print("Oración:", texto)
print("Sentimiento detectado:", emocion)
print("Detalle conteo:", detalle)
