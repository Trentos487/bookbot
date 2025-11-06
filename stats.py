import sys
def get_word_count(): # shows the word count of a book
    book_path = sys.argv[1]
    book = None
    words = None
    with open(book_path) as book:
        file_contents = book.read()
    if book != None:
        words = file_contents.split()
    word_count = len(words)
    print(f"Found {word_count} total words")

def character_count(): # shows the character count in a book
    from collections import Counter
    book_path = sys.argv[1]
    characters = {}
    book = None
    alpha_chars = ""
    with open(book_path) as book:
        file_contents = book.read()
        file_contents = file_contents.lower()
        for char in file_contents:
             if char.isalpha():
                  alpha_chars += char
        char_count = Counter(alpha_chars)
        sort_characters(char_count)

def sort_characters(characters_unsorted): #sorts the characters
        unsorted_list = characters_unsorted
        sorted_list = sorted(unsorted_list.items())
        sorted_list = dict(sorted_list)
        for char in sorted_list.items():
            print(f"{char[0]}: {char[1]}")
get_word_count()
character_count()