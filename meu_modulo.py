def saudar(nome):
    return f"Olá, {nome}! Isso veio de outro arquivo (meu_modulo.py)."

def somar(a, b):
    return a + b

# Como esse arquivo será importado, o bloco abaixo NÃO roda durante o import.
# Ele só roda se você executar: python3 meu_modulo.py
if __name__ == "__main__":
    print("Rodando meu_modulo.py diretamente!")
    print(somar(2, 3))
