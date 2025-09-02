# py -m spacy download pt_core_news_sm

from speech_recognition import Recognizer, Microphone, UnknownValueError, RequestError
from spacy import load

nlp = load("pt_core_news_sm")

def classificar_frase(texto):
    doc = nlp(texto)
    texto_lower = texto.lower().strip()

    # Regra 1: Pergunta
    if texto_lower.endswith("?"):
        return "Pergunta"
    interrogativas = {"quem", "o que", "qual", "quais", "quando", "como", "onde", "por que", "será que"}
    if any(texto_lower.startswith(p) for p in interrogativas):
        return "Pergunta"

    # Regra 2: Comando (primeira palavra verbo no imperativo/infinitivo)
    if len(doc) > 0 and doc[0].pos_ == "VERB":
        imperativas_comuns = {"traga", "faça", "venha", "pare", "olhe", "escute", "fale", "abra", "feche", "pegue"}

        primeira_palavra = doc[0].text.lower()
        if primeira_palavra in imperativas_comuns:
            return "Comando"

        mood = doc[0].morph.get("Mood")
        vform = doc[0].morph.get("VerbForm")
        if "Imp" in mood or "Inf" in vform:
            return "Comando"

    # Caso contrário: Afirmação
    return "Afirmação"


def ouvir_e_classificar():
    recognizer = Recognizer()
    with Microphone() as source:
        print("🎤 Ajustando ao ruído ambiente...")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        print("Fale agora...")
        audio = recognizer.listen(source)

    try:
        texto = recognizer.recognize_google(audio, language="pt-BR")
        print(f"Você disse: {texto}")
        tipo = classificar_frase(texto)
        print(f"Classificação: {tipo}")
    except UnknownValueError:
        print("Não entendi o que foi dito.")
    except RequestError as e:
        print(f"Erro no serviço de reconhecimento: {e}")

if __name__ == "__main__":
    while True:
        ouvir_e_classificar()
        continuar = input("Deseja continuar? (s/n): ").strip().lower()
        if continuar != "s":
            break