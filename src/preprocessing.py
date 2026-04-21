import re
import nltk
from nltk.corpus import stopwords

# Download the stopwords from NLTK
nltk.download('stopwords')

# Create a set of English stopwords
stop_words = set(stopwords.words('english'))


# Function to clean the text data
def clean_text(text):

    # Check if the input is a string, if not return an empty string
    if not isinstance(text, str):
        return ""
    
    # Convert text to lowercase
    text=text.lower()

    # Remove special characters and numbers using regular expressions
    text=re.sub(r'[^a-zA-Z]', ' ', text)

    # Remove stopwords
    text = ' '.join(word for word in text.split() if word not in stop_words)

    return text
