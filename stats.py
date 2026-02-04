def count_words(text):
    words = text.split()
    return len(words)

def number_of_each_characters(text):
    char_count = {}
    for char in text.lower():
        if char in char_count:
            char_count[char] += 1
        else:
            char_count[char] = 1
    return char_count

def sort_on_num(item):
    return item["num"]

def sorted_list_of_dictionary_values(char_count):
    char_count_list = []
    for char, count in char_count.items():
        char_count_list.append({"char": char, "num": count})
        
    char_count_list.sort(reverse=True, key=sort_on_num)
    return char_count_list