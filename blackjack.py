import random

want_to_play = input("Welcome to BlackJack! Do you want to play? (y/n) ").lower()
if want_to_play[0] == "y":
    print("Okay, lets play!")
elif want_to_play[0] == "n":
    print("No problem, see you next time!")
else:
    print("Type either yes/y, or no/n next time")
    quit()

cartas_naipes = ["Espadas","Copas", "Ouros", "Espadas"]
cartas_num = ["2","3","4","5","6","7","8","9","10","Q","J","K","A"]

deck = [(numeros,naipes) for naipes in cartas_naipes for numeros in cartas_num]
deck_shuffle = random.shuffle(deck)

player_hand = [deck.pop(),deck.pop()]
dealer_hand = [deck.pop(),deck.pop()]

def card_value(card):
    if card[0] in ["Q", "J", "K"]:
        return 10
    elif card[0] == "A":
        return 11
    else:
        return int(card[0])


while True:
    total_player_hand = sum(card_value(card) for card in player_hand)
    total_dealer_hand = sum(card_value(card) for card in dealer_hand)
    print(f" Player Hand: {player_hand} '\n' You have {total_player_hand} points","\n",f"Dealer Hand: {dealer_hand[0]}")
    if total_player_hand <= 21:
        choice = input("\n Do you want another card (reply: hit me), or do you want to stop (reply: stop) ")
        if choice.lower() == "hit me":
            new_card = deck.pop()
            player_hand.append(new_card)
        elif choice.lower() == "stop":
            break
        else:
            print ("Invalid choice, try again!")
            continue
    if total_player_hand > 21:
        print("You busted out!")
        print(f"Your hand: {player_hand} - Points: {total_player_hand}")
        print(f"Dealer hand: {dealer_hand} - Points: {total_dealer_hand}")
        quit()
    

while total_dealer_hand < total_player_hand:
    total_dealer_hand = sum(card_value(card) for card in dealer_hand)
    new_card = deck.pop()
    dealer_hand.append(new_card)
    total_dealer_hand += card_value(new_card)


if total_player_hand > total_dealer_hand and total_player_hand <= 21 or total_dealer_hand > 21:
    print("You win!")
    print(f"Player Hand: {player_hand} - Points: {total_player_hand}")
    print(f"Dealer Hand: {dealer_hand} - Points: {total_dealer_hand}")
elif total_player_hand == total_dealer_hand:
    print("It's a tie!")
    print(f"Player Hand: {player_hand} - Points: {total_player_hand}")
    print(f"Dealer Hand: {dealer_hand} - Points: {total_dealer_hand}")
else:
    print("You lost!")
    print(f"Player Hand: {player_hand} - Points: {total_player_hand}")
    print(f"Dealer Hand: {dealer_hand} - Points: {total_dealer_hand}")


