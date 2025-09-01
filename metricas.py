import re
from matplotlib.pyplot import bar, figure, show, title, xlabel, xticks, ylabel
from collections import Counter
from nltk.corpus import stopwords

stopwords_pt = set(stopwords.words('portuguese'))

def processamento_texto(textos):
    textos = textos.lower()
    textos = re.sub(r'[^a-zà-ú\s]', '', textos)  # Remove pontuação e números
    palavras = textos.split()
    palavras = [palavra for palavra in palavras if palavra not in stopwords_pt]
    return palavras

def metricas_basicas(palavras):
    total_palavras = len(palavras)
    tipos_palavras = set(palavras)
    total_tipos_palavras = len(tipos_palavras)
    ttr = (total_tipos_palavras / total_palavras) * 100
    hapax = [w for w, c in Counter(palavras).items() if c == 1]
    return {
        "Total de palavras": total_palavras,
        "Palavras distintas": total_tipos_palavras,
        "TTR (%)": round(ttr, 2),
        "Hapax legomena": len(hapax)
    }

def frequentes(palavras, classificadas, titulo):
    total_palavras = len(palavras)
    tipos_palavras = Counter(palavras)
    palavras_frequentes = tipos_palavras.most_common(classificadas)

    words, counts = zip(*palavras_frequentes)
    percents = [(c / total_palavras) * 100 for c in counts]

    figure(figsize=(10,5))
    bar(words, percents)
    xticks(rotation=45)
    ylabel("Frequência (%)")
    title(f'{classificadas} palavras mais frequentes - {titulo}')

def raras(palavras, classificadas, titulo):
    total_palavras = len(palavras)
    tipos_palavras = Counter(palavras)
    tipos_palavras = {p: q for p, q in tipos_palavras.items() if q > 1}
    palavras_raras = sorted(tipos_palavras.items(), key=lambda x: x[1])[:classificadas]

    words, counts = zip(*palavras_raras)
    percents = [(c / total_palavras) * 100 for c in counts]

    figure(figsize=(10,5))
    bar(words, percents)
    xticks(rotation=45)
    ylabel("Frequência (%)")
    title(f'{classificadas} palavras mais raras - {titulo}')
    show()

if __name__ == "__main__":
    with open("biblia_limpa.txt", "r", encoding="utf-8") as f:
        biblia_textos = f.read()

    palavras_biblia = processamento_texto(biblia_textos)
    metricas_biblia = metricas_basicas(palavras_biblia)
    print("📖 Métricas - Bíblia")
    for titulo, valor in metricas_biblia.items():
        print(f"{titulo}: {valor}")
    frequentes(palavras_biblia, 20, "Bíblia")
    raras(palavras_biblia, 20, "Bíblia")

    with open("artigo_limpo.txt", "r", encoding="utf-8") as f:
        artigo_textos = f.read()

    palavras_artigo = processamento_texto(artigo_textos)
    metricas_artigo = metricas_basicas(palavras_artigo)
    print("\n📰 Métricas - Artigo")
    for titulo, valor in metricas_artigo.items():
        print(f"{titulo}: {valor}")
    frequentes(palavras_artigo, 20, "Artigo")
    raras(palavras_artigo, 20, "Artigo")