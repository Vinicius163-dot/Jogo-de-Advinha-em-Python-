#JOGUINHO DE ACERTAR A POSIÇÃO DA BOLINHA EM PYTHON.

from random import shuffle




def saudação():
    print("======================================================")
    print("SEJA BEM VINDO!")
    print("As regras desse jogo são muito simples, você possui 1 tentativa para acertar a posição da bolinha🏀")
    print("")
    print("Boa Sorte!!!😁")
    print("")
    print("")

saudação()

#Lista Inicial
mylist = ["","","O"]


# Fazer um shuffle("Embaralhar") nessa lista
def shuffle_list(mylist):
    shuffle(mylist)
    return(mylist)

result = shuffle_list(mylist)

#Criar uma função para a tentativa do usuário
def player_guess():
    guess=""
    
    while guess not in ["0","1","2"]:
         guess = input("Escolha um número : 0, 1 ou 2: ")
    
    return int(guess)



# checar se está correto a tentativa
def check_guess(result,myindex):
    if result[myindex] == "O":
        print("Correto!")
        print(result)
        print("")
        print("======================================================")
    else:
        print("Errado!")
        print(result)
        print("")
        print("======================================================")


myindex = player_guess()
check_guess(result,myindex)