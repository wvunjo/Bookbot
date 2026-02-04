import sys

def get_book_text(filepath):
    
    with open(filepath) as f:
        book_text = f.read()
    return book_text


from stats import count_words, number_of_each_characters, sort_on_num, sorted_list_of_dictionary_values

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    book_path = sys.argv[1]
    book_text = get_book_text(book_path)
    word_count = count_words(book_text)
    each_number_of_characters = number_of_each_characters(book_text)
    sorted_chars = sorted_list_of_dictionary_values(each_number_of_characters)
    
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {word_count} total words")
    print("--------- Character Count -------")
    for item in sorted_chars:
        char = item["char"]
        if not char.isalpha():
            continue
        num = item["num"]
        print(f"{char}: {num}")
    print("============= END ===============")
main()
