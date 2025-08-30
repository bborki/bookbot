

def get_book_text(filepath):
    with open(filepath) as f:
        file = f.read()
        return file

def num_of_words(string):
    num = len(string.split())
    return(f"Found {num} total words")

def letter_counter(text):
    dic = {}
    for letter in text.lower():
        if letter not in dic:
            dic[letter] = 1
        else:
            dic[letter] += 1
    return dic

def sorted_letters(dictionary):
    new_dic = dict(sorted(dictionary.items(), key=lambda item: item[1], reverse=True))
    final = []
    for key, value in new_dic.items():
        if key.isalpha():
            final.append((key, value))
        else:
            continue
    return final