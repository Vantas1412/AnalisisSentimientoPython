import json
import pandas as pd
import re
import spacy
import nltk
from nltk.corpus import wordnet as wn

# ---- 1. Cargar modelo de español de Spacy ----
nlp = spacy.load("es_core_news_sm")
# Diccionario base
emociones = {
    "alegría": ["xd","feliz","super", "contento", "alegre", "satisfacer", "emocionar", "entusiasmar", "divertir", "jubilo", "emocionado", "gustar","buen"],
    "tristeza": ["triste", "deprimir", "melancolico", "desanimar", "abatir", "infeliz", "nostalgico", "desdicha","lamentablemente"],
    "enojo": ["baneenlo","banear","reportar","reportenlo","mierda","jodido","joda","joder","estupidez","sonso","report","enojar", "frustrar", "molestar", "irritar", "furioso", "rabia", "odiar", "resentir","reclamar","malo","queja","problema"],
    "miedo": ["dificil","miedo", "temor", "asustar", "inseguro", "preocupar", "nervioso", "alarmar", "ansioso"],
    "sorpresa": ["sorprender", "asombrar"],
    "asco": ["simp","urgido","desprestigiar","desesperado","asco", "repugnante", "desagradable", "desagrado", "repulsivo", "despreciar", "detestar", "rechazar", "abominable", "nauseabundo","funar"]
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



# ---- 2. Cargar JSON ----
with open("chats/invierno.json", "r", encoding="utf-8") as f:
    data = json.load(f)

messages = data["messages"]
msgs = [m for m in messages if m["type"] == "message"]

# ---- 3. Extraer texto ----
def extraer_texto(m):
    if isinstance(m["text"], str):
        return m["text"]
    elif isinstance(m["text"], list):
        return "".join(t if isinstance(t, str) else t.get("text", "") for t in m["text"])
    return ""

# ---- 4. Función para extraer emojis ----
def extraer_emojis(texto):
    emoji_pattern = re.compile("[\U0001F300-\U0001F9FF\U00002600-\U000027BF]+", flags=re.UNICODE)
    return emoji_pattern.findall(texto)

# ---- 5. Función para detectar propaganda ----
def es_propaganda(texto):
    texto_lower = texto.lower()
    if re.search(r"^x\d+$|[0-9️⃣]", texto, re.IGNORECASE):
        return True
    if "#" in texto:
        return True
    if re.search(r"https?://|www\.|\.org|\.com|\.io|bit\.ly", texto_lower):
        return True
    palabras_propaganda = [
        "curso", "certificado", "automatizador", "inscripción", 
        "formulario", "plataforma", "inicio", "reto", "evento"
    ]
    if any(p in texto_lower for p in palabras_propaganda):
        return True
    if len(texto) > 200:
        return True
    return False



# ---- 7. Tokenización y lematización con Spacy ----
stop_words = nlp.Defaults.stop_words

def procesar_texto(texto):
    texto_limpio = limpiar_texto(texto)
    doc = nlp(texto_limpio)
    tokens = {token.lemma_ for token in doc if token.text not in stop_words and token.is_alpha}
    return tokens

# ---- 8. Construir DataFrame ----
df = pd.DataFrame([{
    "id": m["id"],
    "date": m["date"],
    "sender": m.get("from", None),
    "sender_id": m.get("from_id", None),
    "reply_to": m.get("reply_to_message_id", None),
    "text": extraer_texto(m)
} for m in msgs])

# ---- 9. Filtrar propaganda ----
df = df[~df["text"].astype(str).apply(es_propaganda)]

# ---- 10. Imputar mensajes tipo X2, X3 ----
pattern_repetir = re.compile(r"^x\d+$", re.IGNORECASE)
ultimo_valido = ""
clean_texts = []

for t in df["text"]:
    if pattern_repetir.match(t):
        clean_texts.append(ultimo_valido)
    else:
        clean_texts.append(t)
        ultimo_valido = t

df["text"] = clean_texts

# ---- 11. Extraer emojis ----
df["emojis"] = df["text"].apply(extraer_emojis)

# ---- 12. Limpiar y tokenizar ----
df["clean_text"] = df["text"].astype(str).apply(limpiar_texto)
df["tokens"] = df["text"].apply(procesar_texto)

# ---- 13. Eliminar mensajes vacíos ----
df = df[df["clean_text"] != ""]

# ---- 15. Clasificar sentimiento de cada mensaje ----
def clasificar_mensaje(tokens):  # lematiza y quita stopwords
    emocion, detalle = clasificar_sentimiento(tokens)
    return emocion

# Crear columna 'sentimiento'
df["sentimiento"] = df["tokens"].apply(clasificar_mensaje)

# ---- 16. Guardar dataset final con sentimiento ----
df.to_csv("invierno_sentimiento.csv", index=False, encoding="utf-8")

# Mostrar ejemplo
print(df[["text", "clean_text", "tokens", "emojis", "sentimiento"]].head())