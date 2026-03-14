import re
from collections import Counter
from pathlib import Path

# r"\b\w+\b" matches any sequence of word characters (letters, digits, and underscores) that are surrounded by word boundaries (spaces, punctuation, etc.). This effectively captures individual words in the text.
# r"(?<=[.!?])+" matches any position in the text that is immediately preceded by a period (.), exclamation mark (!), or question mark (?). This is used to identify the end of sentences.
# "\n\n" matches double newlines, which are often used to separate paragraphs in text.


def read_text_file(file_path):
    #TODO Read the contents of the text file into a python string variable. 
    text = Path(file_path).read_text(encoding='utf-8')
    return text

def count_specific_word(text, word):
    #TODO Implement function that counts the number of occurences for a given word
    word_count = 0
    
    for palabra in re.findall(r"\b\w+\b", text):
        if palabra == word:
            word_count += 1

    #print(word_count)
    return word_count

def identify_most_common_word(text):
    #TODO Implement function that identifies the most common word in the text.
    most_common_word = ""

    frequency_dict = {}

    for word in re.findall(r"\b\w+\b", text):
        if word in frequency_dict:
            frequency_dict[word] += 1
        else:
            frequency_dict[word] = 1

    max_frequency = 0
    for key, value in frequency_dict.items():
        if value > max_frequency:
            max_frequency = value
            most_common_word = key

    print(most_common_word)
    return most_common_word

def calculate_average_word_length(text):
    #TODO Implement function that calculates the average length of all words in the text.
    #Punct and special characters should be excluded.
    total_letter_count = 0
    total_word_count = 0

    for word in re.findall(r"\b\w+\b", text):
        total_letter_count += len(word)
        total_word_count += 1

    average_word_length = total_letter_count/total_word_count if total_word_count > 0 else 0

    #print(average_word_length)
    return average_word_length

def count_paragraphs(text):
    #TODO Implement function that counts the total number of paragraphs in the text.
    #Define paragraphs on empty line breaks
    paragraph_count = len(re.findall(r"\n\n", text))+1

    #print(paragraph_count)
    return paragraph_count

def count_sentences(text):
    #TODO Implement function that counts the number of sentences in the text.
    #Define sentences based on punctuation marks.
    sentence_count = 0

    if text == "":
        return 1 #the test classifies it as one sentence.
    sentence_list = (re.findall(r"(?<=[.!?])+", text))

    while sentence_list:
        sentence_list.pop()
        sentence_count += 1
        

    #print(sentence_count)
    return sentence_count
