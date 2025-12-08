import random 
def generate_random_word(length):
    letters = 'abcdefghijklmnopqrstuvwxyz'
    return ''.join(random.choice(letters) for i in range(length))
def main():
    word_length = 1
    random_word = generate_random_word(word_length)
    print(f'Generated random word: {random_word}')

if __name__ == "__main__":
    main()