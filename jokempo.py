import random

lista=[1,2,3]

print("======JOGO DE JOKEMPÔ======")
print("suas opções:\nPEDRA(1)\nPAPEL(2)\nTESOURA(3)\n")

escolha= input("Digite sua jogada: ")
robo= random.choice(lista)

print("DIGITE pare PARA PARAR O GAME")

while escolha!= "pare":
    if robo==1:
        if escolha=="1":
            print("Vocês dois escolheram PEDRA, temos um empate")
        elif escolha=="2":
            print("Você escolheu PAPEL e o robô escolheu PEDRA ")
            print("Parabéns você ganhou!!")
        elif escolha=="3":
            print("Você escolheu TESOURA e o robô escolheu PEDRA ")
            print("Você perdeu!!")

    elif robo==2:
        if escolha=="2":
            print("Vocês dois escolheram PAPEL, temos um empate")
        elif escolha=="1":
            print("Você escolheu PEDRA e o robô escolheu PAPEL ")
            print("Você perdeu!!")
        elif escolha=="3":
            print("Você escolheu TESOURA e o robô escolheu PAPEL ")
            print("Parabéns, você ganhou!!")

    elif robo==3: 
        if escolha=="3":
            print("Vocês dois escolheram TESOURA, temos um empate")
        elif escolha=="2":
            print("Você escolheu PAPEL e o robô escolheu TESOURA ")
            print("Você perdeu!!")
        elif escolha=="1":
            print("Você escolheu PEDRA e o robô escolheu TESOURA ")
            print("Parabéns, você ganhou!!")
    
    print("\nsuas opções:\nPEDRA(1)\nPAPEL(2)\nTESOURA(3)\n")
    escolha= input("Digite sua jogada: ")


print("Obrigado por jogar nosso jogo!")