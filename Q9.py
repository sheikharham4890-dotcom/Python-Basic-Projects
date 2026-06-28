import math

try:
    sentence = input("Enter a sentence: ")

    words = sentence.split()
    unique_words = set(words)

    print("Unique words in sorted order:")
    for word in sorted(unique_words):
        print(word)

    print("Square of total unique words:", math.pow(len(unique_words), 2))

except Exception as e:
    print("An error occurred:", e)