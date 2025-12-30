from sklearn.feature_extraction.text import TfidfVectorizer
import numpy as np
from nltk.corpus import stopwords

stop_words_pt = stopwords.words("portuguese")

def extract_category_name(text: str) -> str:
    """
    Extrai a palavra-chave mais relevante de um único texto para gerar o nome da categoria
    """
    vectorizer = TfidfVectorizer(
        stop_words=stop_words_pt,
        ngram_range=(1, 2)
    )
    # TfidfVectorizer precisa de uma lista, mesmo que seja apenas um texto
    X = vectorizer.fit_transform([text])

    scores = np.asarray(X.mean(axis=0)).ravel()
    keywords = np.array(vectorizer.get_feature_names_out())

    # Retorna apenas a palavra-chave mais relevante
    top_keyword = keywords[scores.argsort()[-1:]][::-1][0]
    return top_keyword
