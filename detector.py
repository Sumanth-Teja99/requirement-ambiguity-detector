import spacy

nlp = spacy.load("en_core_web_sm")

AMBIGUOUS_WORDS = [
    "fast", "quick", "efficient", "user-friendly",
    "easy", "secure", "reliable", "scalable", "simple"
]

def split_sentences(text):
    doc = nlp(text)
    return [sent.text.strip() for sent in doc.sents]

def detect_ambiguity(sentence):
    sentence = sentence.lower()
    found = []

    for word in AMBIGUOUS_WORDS:
        if word in sentence:
            found.append(word)

    return found