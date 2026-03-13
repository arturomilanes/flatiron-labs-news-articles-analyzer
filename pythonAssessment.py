import re
from collections import Counter
from pathlib import Path


# r"\b\w+\b" matches any sequence of word characters (letters, digits, and underscores) that are surrounded by word boundaries (spaces, punctuation, etc.). This effectively captures individual words in the text.
# r"(?<=[.!?])+" matches any position in the text that is immediately preceded by a period (.), exclamation mark (!), or question mark (?). This is used to identify the end of sentences.
# "\n\n" matches double newlines, which are often used to separate paragraphs in text.

def read_text_file(file_path):
    #TODO Read the contents of the text file into a python string variable. 
    return

def count_specific_word(text, word):
    #TODO Implement function that counts the number of occurences for a given word
    return

def identify_most_common_word(text):
    #TODO Implement function that identifies the most common word in the text.
    return

def calculate_average_word_length(text):
    #TODO Implement function that calculates the average length of all words in the text.
    #Punct and special characters should be excluded.
    return

def count_paragraphs(text):
    #TODO Implement function that counts the total number of paragraphs in the text.
    #Define paragraphs on empty line breaks
    return

def count_sentences(text):
    #TODO Implement function that counts the number of sentences in the text.
    #Define sentences based on punctuation marks.
    return
