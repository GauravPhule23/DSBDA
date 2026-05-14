import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer, WordNetLemmatizer
from nltk import pos_tag
from sklearn.feature_extraction.text import TfidfVectorizer
# Download required datasets
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('averaged_perceptron_tagger')
nltk.download('wordnet')
document = """Natural Language Processing (NLP) enables computers to understand human language.
It involves tokenization, stemming, and lemmatization."""

nltk.download('punkt_tab')

from nltk.tokenize import word_tokenize
tokens = word_tokenize(document)
print("Tokens:\n", tokens)

nltk.download('averaged_perceptron_tagger_eng')
pos_tags = pos_tag(tokens)
print("POS Tags:\n", pos_tags)

stop_words = set(stopwords.words('english'))
filtered_tokens = [word for word in tokens if word.lower() not in stop_words]
print("After Stopword Removal:\n", filtered_tokens)

ps = PorterStemmer()
stemmed_words = [ps.stem(word) for word in filtered_tokens]
print("Stemmed Words:\n", stemmed_words)

lemmatizer = WordNetLemmatizer()
lemmatized_words = [lemmatizer.lemmatize(word) for word in filtered_tokens]
print("Lemmatized Words:\n", lemmatized_words)

from collections import Counter
term_count = Counter(lemmatized_words)
total_terms = len(lemmatized_words)
tf = {word: count/total_terms for word, count in term_count.items()}
print("Term Frequency:\n", tf)

documents = [
document,
"Language processing is important.",
"Computers understand language."
]
vectorizer = TfidfVectorizer(stop_words='english')
tfidf_matrix = vectorizer.fit_transform(documents)
feature_names = vectorizer.get_feature_names_out()
print("Feature Names:\n", feature_names)
print("\nTF-IDF Matrix:\n", tfidf_matrix.toarray())