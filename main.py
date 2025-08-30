import sys
from stats import num_of_words
from stats import get_book_text
from stats import letter_counter
from stats import sorted_letters

if len(sys.argv) < 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)
else:
    file_path = sys.argv[1]


def main():
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {file_path}")
    text = get_book_text(file_path)
    words = num_of_words(text)
    print("----------- Word Count ----------")
    print(words)
    count = letter_counter(text)
    sor = sorted_letters(count)
    print("--------- Character Count -------")

    for key, value in sor:
        print(f"{key}: {value}")
    
    print("============= END ===============")
main()