
# learn_english_full.py
import pyttsx3

# Inicializar motor de voz
engine = pyttsx3.init()
engine.setProperty('rate', 150)

# Lista completa de ejercicios
exercises = [
    {"sentence": "I ___ happy.", "answer": "am"},
    {"sentence": "She ___ a new car yesterday.", "answer": "had"},
    {"sentence": "We ___ to the park last week.", "answer": "went"},
    {"sentence": "Can you ___ me the answer?", "answer": "tell"},
    {"sentence": "I ___ my homework every day.", "answer": "do"},
    {"sentence": "They ___ a cake yesterday.", "answer": "made"},
    {"sentence": "I ___ the answer before.", "answer": "known"},
    {"sentence": "Look! I ___ a bird.", "answer": "see"},
    {"sentence": "I ___ my keys.", "answer": "find"},
    {"sentence": "He ___ from 9 to 5.", "answer": "works"}
]

score = 0

print("¡Bienvenido a la práctica completa de inglés con los 20 verbos más usados!\n")

for ex in exercises:
    user_input = input(ex["sentence"] + " ").strip().lower()
    if user_input == ex["answer"]:
        print("✅ Correcto!")
        score += 1
    else:
        print(f"❌ Incorrecto. La respuesta correcta es: {ex['answer']}")

    # Pronunciar la oración completa
    engine.say(ex["sentence"].replace("___", ex["answer"]))
    engine.runAndWait()

print(f"\nTu puntuación final: {score}/{len(exercises)}")
