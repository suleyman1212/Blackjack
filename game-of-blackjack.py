import random

def game_of_blackjack(cards):
    choice0 = str(input("Would you like to play a game of Blackjack? Type 'y' or 'n': "))
    if choice0 == "y":
        myList = []
        otList = []

        for a in range(2):
            value = random.randint(0, len(cards)-1)
            myList.append(cards[value])

        for b in range(2):
            value = random.randint(0, len(cards)-1)
            otList.append(cards[value])

        def game():
            print(f"Your cards: {myList}, which set your current score to {sum(myList)}")
            print(f"Computer's first card is: {otList[0]}")

            choice1 = str(input(f"Type 'y' to get another card, type 'n' to pass: "))
            if choice1 == "y":
                value = random.randint(0, len(cards)-1)
                myList.append(cards[value])

                if sum(myList) < 16:
                    print("You lost due to having less than 16 points!")
                    game_of_blackjack(cards)
                elif sum(myList) > 21:
                    print("You lost due to having more than 21 points!")
                    game_of_blackjack(cards)
                elif sum(otList) < 16 or sum(otList) > 21:
                    print("You won!")
                    game_of_blackjack(cards)
                else:
                    game()  # Continue the game if no win/loss condition is met

            elif choice1 == "n":
                if sum(myList) < 16:
                    print("You lost due to having less than 16 points!")
                    game_of_blackjack(cards)
                elif sum(myList) > 21:
                    print("You lost due to having more than 21 points!")
                    game_of_blackjack(cards)
                elif sum(otList) < 16 or sum(otList) > 21:
                    print("You won!")
                    game_of_blackjack(cards)
                elif sum(myList) > sum(otList):
                    print("You won!")
                    game_of_blackjack(cards)
                else:
                    print("Computer won!")
                    game_of_blackjack(cards)

        game()

    else:
        return None

game_of_blackjack([11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10])