import pandas as pd
import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud

# Download necessary NLTK data (only needs to be done once)
try:
    nltk.data.find('sentiment/vader_lexicon')
except LookupError:
    nltk.download('vader_lexicon')

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')

try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

# Sample review data (replace with your actual data source)
data = {'review': [
    "This product is amazing! I love the features and the build quality.",
    "The service was terrible. I waited for hours and no one helped me.",
    "It's okay, nothing special. The price is a bit high for what it offers.",
    "I'm extremely disappointed. The product broke after only a week.",
    "Great value for money! Highly recommended.",
    "The staff was very friendly and helpful. I had a great experience.",
    "The product is good but the shipping was very slow.",
    "Absolutely the worst experience ever. Avoid this company!",
    "I am very happy with my purchase. It exceeded my expectations.",
    "The product is decent, but the instructions were unclear."
]}
df = pd.DataFrame(data)

# Initialize sentiment analyzer
sid = SentimentIntensityAnalyzer()

# Function to calculate sentiment scores
def get_sentiment_score(text):
    return sid.polarity_scores(text)['compound']

# Apply sentiment analysis
df['sentiment_score'] = df['review'].apply(get_sentiment_score)

# Classify sentiment
def classify_sentiment(score):
    if score > 0.05:
        return 'Positive'
    elif score < -0.05:
        return 'Negative'
    else:
        return 'Neutral'

df['sentiment'] = df['sentiment_score'].apply(classify_sentiment)

# --- Text Preprocessing for Theme Extraction ---
stop_words = set(stopwords.words('english'))

def preprocess_text(text):
    text = text.lower()
    tokens = word_tokenize(text)
    tokens = [w for w in tokens if w.isalpha()]  # Remove non-alphabetic tokens
    tokens = [w for w in tokens if not w in stop_words]
    return tokens

df['tokens'] = df['review'].apply(preprocess_text)

# Combine all tokens into a single list
all_tokens = []
for tokens in df['tokens']:
    all_tokens.extend(tokens)

# Calculate word frequencies
word_frequencies = pd.Series(all_tokens).value_counts()

# Get the top N most frequent words (themes)
top_n = 10
top_themes = word_frequencies.head(top_n)

# --- Visualization ---
# Sentiment Distribution
plt.figure(figsize=(8, 6))
sns.countplot(x='sentiment', data=df, palette='viridis')
plt.title('Sentiment Distribution of Reviews')
plt.xlabel('Sentiment')
plt.ylabel('Number of Reviews')
plt.show()

# Top Themes Bar Chart
plt.figure(figsize=(10, 6))
top_themes.plot(kind='bar', color='skyblue')
plt.title(f'Top {top_n} Trending Themes')
plt.xlabel('Themes')
plt.ylabel('Frequency')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.show()

# Word Cloud
text = " ".join(all_tokens)
wordcloud = WordCloud(width=800, height=400, background_color="white").generate(text)

plt.figure(figsize=(10, 5))
plt.imshow(wordcloud, interpolation='bilinear')
plt.axis("off")
plt.title("Word Cloud of Review Themes")
plt.show()

# Print sentiment analysis results
print("\nSentiment Analysis Results:")
print(df[['review', 'sentiment', 'sentiment_score']])
print("\nTop Themes:")
print(top_themes)