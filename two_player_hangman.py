import random
print('Welcome to the two player hangman game!')
player_1_pts=0
player_2_pts=0


def game():
    global player_1_pts
    global player_2_pts
    word=input('Player 1 enter in a word for Player 2 to guess: ')
    print('\n'*10)
    guess_word=['_']*len(word)
    max_attempts=10
    attempts=0

    guess_letters=[]

    
    print(f'word: {' '.join(guess_word)}')
    while attempts < max_attempts and '_' in guess_word:
        guess=input('\nEnter in a letter: ').lower()

        if not guess.isalpha() or len(guess)!=1:
            print('Please enter a valid input!')
            continue

        if guess in guess_letters:
            print('You have already guessed that letter')
            continue

        guess_letters.append(guess)

        if guess in word:
            print(f'Nice guess {guess} is in the word!')
            for i in range(len(word)):
                if word[i] == guess:
                    guess_word[i]=guess

        else:
            attempts+=1
            print(f'Wrong guess, you have {max_attempts-attempts} left!')
        print(f'word: {' '.join(guess_word)}')

        if not '_' in guess_word:
            print(f'Good job you have guessed the word, the word was {word}')
            player_1_pts+=1
            print(f'Player 1 points: {player_1_pts}')
            break
        if attempts==max_attempts:
            print(f'You have ran out of attempts, the word was {word}')
            print(f'Player 1 points: {player_1_pts}')
        
        
    word=input('Player 2 enter in a word for Player 1: ')

    print('\n'*10)
    guess_word=['_']*len(word)
    max_attempts=10
    attempts=0

    guess_letters=[]

    
    print(f'word: {' '.join(guess_word)}')
    while attempts < max_attempts and '_' in guess_word:
        guess=input('\nEnter in a letter: ').lower()

        if not guess.isalpha() or len(guess)!=1:
            print('Please enter a valid input!')
            continue

        if guess in guess_letters:
            print('You have already guessed that letter')
            continue

        guess_letters.append(guess)

        if guess in word:
            print(f'Nice guess {guess} is in the word!')
            for i in range(len(word)):
                if word[i] == guess:
                    guess_word[i]=guess

        else:
            attempts+=1
            print(f'Wrong guess, you have {max_attempts-attempts} left!')
        print(f'word: {' '.join(guess_word)}')

        if not '_' in guess_word:
            print(f'Good job you have guessed the word, the word was {word}')
            player_2_pts+=1
            print(f'Player 2 points: {player_2_pts}')
            break
        if attempts==max_attempts:
            print(f'You have ran out of attempts, the word was {word}')
            print(f'Player 2 points: {player_2_pts}')
        


for i in range(3):
    game()

if player_1_pts>player_2_pts:
    print(f'Congratulations player 1 you won the game with {player_1_pts} points!')
elif player_2_pts>player_1_pts:
    print(f'Congratulations player 2 you won the game with {player_2_pts} points!')
elif player_2_pts==player_1_pts:
    print(f'The game was a tie with {player_1_pts} each')
