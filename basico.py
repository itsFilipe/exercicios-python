# aqui eu comecaria com bilbioteca se fosse cpp
# como é a main de python? precisa?

def main():
    nome = input("Digite seu nome: ")
    print(f"Olá, {nome}!")

    a = int(input("Digite o primeiro valor: "))
    b = int(input("Digite o segundo valor: "))

    resultado = a / b
    print(f"O resultado foi {resultado}") #como pula linha?

    a, b = b, a 
    print(f"troquei os valores, a: {a} | b: {b}")
    print(f"os tipos das variaveis sao: a {type(a)} b {type(b)}")

if __name__ == "__main__":
    main()
