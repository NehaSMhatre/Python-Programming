# Task 3: Sentence analysis using a function
import re

def analyze_sentence(sentence):
    words = re.findall(r"[A-Za-z0-9']+", sentence.lower())
    if not words:
        return 0, "", {}
    word_count = len(words)
    longest_word = max(words, key=len)
    frequency = {}
    for word in words:
        frequency[word] = frequency.get(word, 0) + 1
    return word_count, longest_word, frequency

text = input("Enter a sentence: ")
count, longest, word_frequency = analyze_sentence(text)
print("Number of words:", count)
print("Longest word:", longest if longest else "None")
print("Word frequency:")
for word, times in word_frequency.items():
    print(f"{word}: {times}")
