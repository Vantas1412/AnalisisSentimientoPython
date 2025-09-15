from spellchecker import SpellChecker

# Cargar en español
spell = SpellChecker(language="es")

texto = "Hola"
palabras = texto.split()

# Corregir palabra por palabra
corregidas = [spell.correction(p) for p in palabras]
print(" ".join(corregidas))
