#sentence tokenization
from nltk.tokenize import sent_tokenize
import nltk
nltk.download('punkt_tab')

text = "Artificial Intelligence is transforming industries. NLP is a key part of AI. Tokenization is the first NLP step."
sentences = sent_tokenize(text)
print(sentences)

# word tokenization
from nltk.tokenize import word_tokenize

text = "NLP is powerful. It is used in chatbots."
words = word_tokenize(text)
print(words)

# stemming 

from nltk.stem import PorterStemmer

stemmer = PorterStemmer()
words = ["playing", "played", "plays", "happily", "studies"]

stemmed_words = [stemmer.stem(word) for word in words]
print(stemmed_words)


# lemmatization
from nltk.stem import WordNetLemmatizer
import nltk
nltk.download('wordnet')

lemmatizer = WordNetLemmatizer()
words = ["running", "cars", "better", "children", "feet"]

lemmatized_words = [lemmatizer.lemmatize(word) for word in words]
print(lemmatized_words)

# task-5
from nltk.stem import PorterStemmer
from nltk.stem import WordNetLemmatizer

nltk.download('wordnet')

stemmer = PorterStemmer();
lemmatizer = WordNetLemmatizer();

words = ["playing", "played", "plays", "happily", "studies"]

for word in words:
    stem = stemmer.stem(word)
    lemma = lemmatizer.lemmatize(word)
    print(f"word: {word} | stem: {stem} | lemma: {lemma}") 

# Bonus task
lemmatizer = WordNetLemmatizer()

print(lemmatizer.lemmatize("playing"))          # default pos='n'
print(lemmatizer.lemmatize("playing", pos='v'))
print(lemmatizer.lemmatize("better", pos='a'))  
print(lemmatizer.lemmatize("running", pos='v')) 
print(lemmatizer.lemmatize("happily", pos='r')) 

