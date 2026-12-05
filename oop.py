class Veiculo:
    def __init__(self, marca, ano):
        self.marca = marca
        self.ano = ano

    def mover(self):
        return f"{self.marca} ({self.ano}) está se movendo."


class Carro(Veiculo):
    def __init__(self, marca, ano, portas):
        # Chama o __init__ da classe mãe (Veiculo) para definir marca e ano
        super().__init__(marca, ano)
        self.portas = portas

    # Sobrescreve o método mover() da classe mãe (polimorfismo)
    def mover(self):
        return f"Carro {self.marca} ({self.ano}, {self.portas} portas) está rodando na estrada."


class Moto(Veiculo):
    def __init__(self, marca, ano, cilindradas):
        super().__init__(marca, ano)
        self.cilindradas = cilindradas

    # Sobrescreve o método mover() da classe mãe (polimorfismo)
    def mover(self):
        return f"Moto {self.marca} ({self.ano}, {self.cilindradas}cc) está acelerando."


def main():
    carro = Carro("Toyota", 2022, 4)
    moto = Moto("Honda", 2024, 300)

    # Polimorfismo: a mesma chamada v.mover() se comporta diferente para cada objeto
    garagem = [carro, moto]
    for v in garagem:
        print(v.mover())


if __name__ == "__main__":
    main()
