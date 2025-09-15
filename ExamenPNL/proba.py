from pysentimiento import create_analyzer
import time as t 
t1=t.time()
# Crear analizador de emociones en español
analyzer = create_analyzer(task="emotion", lang="es")

# Ejemplo
texto = "Hoy estoy muy feliz y agradecido por todo lo que tengo."
resultado = analyzer.predict(texto)
t2=t.time()
print("Tiempo de ejecución:",t2-t1)
print(resultado.output)      # etiqueta principal (ej: "joy")
print(resultado.probas)      # probabilidades por emoción
