
def main():
    while True:
        n = int(input("Digite um numero inteiro, ou zero para sair: "))
        if n == 0:  
            print("Tchau")
            break 
        elif n < 0:
            print("Numero negativo eh ignorado")
            continue
        else:
            if n % 2 == 0:
                print(f"{n} eh par")
            else:
                print(f"{n} eh impar")

            if n == 1:
                eh_primo = False
            else:
                eh_primo = True
                for i in range(2, int(n ** 0.5) + 1):
                    if n % i == 0:
                        eh_primo = False
                        break

            if eh_primo:
                print(f"{n} eh primo")
            else:
                print(f"{n} nao eh primo")
    
if __name__ == "__main__":
    main()