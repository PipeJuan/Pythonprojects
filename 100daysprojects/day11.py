"""Black Jack Game"""

#Special Condition
"""Infinite deck of cards
When a card is drawn it will not be removed from the deck
1. Resolver el iniicio del programa y la continuación del juego: acabar la partida todo vuelve a empezar
2. Selección aleatoria de los cartas para crupier y para jugador, el crupier solo muestra 1 de las 2 dadas
3. Al jugador se le muestran las dos cartas y se le pregunta si quiere otra carta o no, si quiere otra carta se le da otra carta y se le vuelve a preguntar
NOTA IMPORTANTE: si el jugador se pasa de 21 pierde automáticamente, no importa cuanto tenga el crupier
NOTA IMPORTANTE: Si el dealer continua sacando cartas hasta que tenga 17 o más, si se pasa de 21 pierde automáticamente
NOTA IMPORTANTE: Si ambos sacan el mismo número de puntos, es draw
4. si no quiere otra carta el crupier muestra su segunda carta y se comparan los resultados
"""


from random import choice




def init():
    #Inicialización del juego 
    exit = False
    print("Welcome to your personal Blackjack game")
    cards = [11,2,3,4,5,6,7,8,9,10,10,10,10]

    while exit != True :







            #Volver a jugar
            try: 
                decision = input("Do you want to play a game of Blackjack again? Type 'y' or 'n': ")
            except ValueError:
                print("Please enter a valid input")

            if decision == 'y':
                print("Starting a new game...")
            else:
                exit = True
                print("Thanks for playing!")


if __name__ == '__main__':
    init ()