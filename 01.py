import random
file_name = 'words.txt'
random_word_number = random.randint(0, 50)
with open(file_name, 'r') as file:
    lines = file.readlines()
    random_word = lines[random_word_number].strip()

list_of_characters = list(random_word)
print("Welcome to the character guessing game!")
print("Try to guess all the characters in the word.")
print("Choose your option!")
print("1. Play")
print("2. Scores")
print("3. Exit")
option = input("Enter your choice (1, 2, or 3): ")

match option:
    case '1':
        possibility = 0
        hit = 0
        wrong = 0
        print("Starting the game...")
        print(f"The word has {len(random_word)} characters.")
        while possibility != 5:
            user_input = input("Enter a character: ")
            if user_input in list_of_characters:
                print(f"The character '{user_input}' is in the word.")
                list_of_characters.remove(user_input)
                hit += 1
            else:
                print(f"The character '{user_input}' is not in the word.")
                possibility += 1
                print(f"You have {5 - possibility} attempts left.")
                wrong += 1
        if not list_of_characters:
            print("Congratulations! You've guessed all the characters in the word.")
            exit()
        else:
            print(f"Sorry, you've used all your attempts. The word was '{random_word}'.")
            print(f"You had {hit} hits and {wrong} wrong attempts.")
            exit()
        with open('scores.txt', 'w') as score_file:
            score_file.write(f"Word: {random_word}, Hits: {hit}, Wrong Attempts: {wrong}\n")
    case '2':
        with open('scores.txt', 'r') as file:
            lines = file.readlines()
            for line in lines:
                print(line.strip())
    case '3':
        print("Exiting the game. Goodbye!")
        exit()
    case _:
        print("Invalid option. Please restart the game.")
        exit()
