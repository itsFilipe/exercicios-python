# 1. Importando módulos da biblioteca padrão do Python (já vêm instalados)
import math
from random import choice

# 2. Importando o seu próprio módulo (arquivo meu_modulo.py na mesma pasta)
import meu_modulo
from meu_modulo import somar

def main():
    # Usando math e choice
    raiz = math.sqrt(16)
    linguagens = ["Python", "C++", "C"]
    sorteada = choice(linguagens)
    print(f"Raiz de 16: {raiz} | Linguagem sorteada: {sorteada}")

    # Usando seu próprio módulo
    print(meu_modulo.saudar("Filipe"))
    print(f"Soma via módulo: {somar(10, 25)}")

if __name__ == "__main__":
    main()
