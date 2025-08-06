import random
print("João Vitor Rocha Honaiser")
print("Prova de Introdução a Programação")

numsec = random.randint(1,100)
tentativas = 0

while True: 
    chute = int(input("Digite um número"))
    tentativas =+ 1 

    if chute < numsec:
        print("Tente um número maior")
    elif chute > numsec:
        print("Tente um número menor")
    else:
        print(f"Parabéns Você acertou o número secreto em {tentativas} tentativas! ")
    break