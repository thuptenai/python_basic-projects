name = ['t','h','u','p','t','e','n']
word_display = ['_'] * len(name)
score = 5

hangman_stages = [
    """
    |----
    |  |
    |  0
    | /|\\   
    | /|
    |
  ------
    """,
    """
    |----
    |  |
    |  0
    | /|\\   
    | /
    |
  ------
    """,
    """
    |----
    |  |
    |  0
    | /|\\
    |
    |
  ------
    """,
    """
    |----
    |  |
    |  0
    | /|
    |
    |
  ------
    """,
    """
    |----
    |  |
    |  0
    |
    |
    |
  ------
    """
]

current_position = 0

while score > 0 and current_position < len(name):
    print(' '.join(word_display))
    hangman = input(f"Enter letter {current_position + 1}: ")
    
    if hangman == name[current_position]:
        print("Correct!")
        word_display[current_position] = name[current_position]
        current_position += 1
    else:
        print("Wrong!")
        score -= 1
        if score > 0:
            print(hangman_stages[score-1])

if score == 0:
    print("DEATH")
    print("You lost!")
elif current_position == len(name):
    print("You win!")
    print(f"The word is = {' '.join(name)}")