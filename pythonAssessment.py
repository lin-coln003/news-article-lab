
import re

# Read the news article
with open("news_article.txt", "r", encoding="utf-8") as file:
    article_text = file.read()


# 1. Count occurrences of a specific word
def count_specific_word(text, word):
    if not word:
        return 0

    text = text.lower()
    word = word.lower()

    count = 0
    index = 0

    while index < len(text):
        if text[index:index + len(word)] == word:
            count += 1

        index += 1

    return count


# 2. Identify the most common word
def identify_most_common_word(text):
    words = re.findall(r"\b\w+\b", text.lower())

    if not words:
        return None
    else:
        word_counts = {}

        # Use a for loop
        for word in words:
            if word in word_counts:
                word_counts[word] += 1
            else:
                word_counts[word] = 1

        most_common = max(word_counts, key=word_counts.get)

        return most_common


# 3. Calculate average word length
def calculate_average_word_length(text):
    words = re.findall(r"\b\w+\b", text)

    if not words:
        return 0
    else:
        total_length = 0

        # Use a for loop
        for word in words:
            total_length += len(word)

        average = total_length / len(words)

        return float(average)


# 4. Count the number of paragraphs

def count_paragraphs(text):
    if not text.strip():
        return 1
    else:
        paragraphs = re.split(r"\n\s*\n", text.strip())

        count = 0

        for paragraph in paragraphs:
            if paragraph.strip():
                count += 1

        return count


# 5. Count the number of sentences
def count_sentences(text):
    if not text.strip():
        return 1
    else:
        sentences = re.findall(r"[^.!?]+[.!?]+", text)

        return len(sentences)


# Display the results
search_word = "the"

print("NEWS ARTICLE ANALYSIS")
print("======================")

print("Specific word count:",
      count_specific_word(article_text, search_word))

print("Most common word:",
      identify_most_common_word(article_text))

print("Average word length:",
      round(calculate_average_word_length(article_text), 2))

print("Number of paragraphs:",
      count_paragraphs(article_text))

print("Number of sentences:",
      count_sentences(article_text))
