import json
from enum import StrEnum, auto

class Categorias(StrEnum):
    ALIMENTACAO = auto()
    TRANSPORTE = auto()
    FAMILIA = auto()
    PRESENTE = auto()

    @classmethod
    def listar(cls):
        for indice, categoria in enumerate(cls, start=1):
            print(f"{indice} - {categoria}")

    @classmethod
    def selecionar(cls, numero: int):
        lista_categorias = list(cls)
        if 1 <= numero <= len(lista_categorias):
            return lista_categorias[numero - 1]
        raise ValueError("Categoria inválida")

    #preciso entender a diferenca de classmethod e staticmethod, e quando usar cada um.

class Gasto:
    ## tipagem fixa
    def __init__(self, categoria: Categorias | str, descricao: str, valor: float):
        self.categoria: Categorias = Categorias(categoria)
        self.descricao: str = descricao
        self.valor: float = valor
        
    def __str__(self):
        return f"[{self.categoria}] {self.descricao} R${self.valor:.2f}"

    def to_dict(self):
        return {
            "categoria": self.categoria.value,
            "descricao": self.descricao,
            "valor": self.valor
        }

    @classmethod
    def from_dict(cls, dados):
        return cls(dados["categoria"], dados["descricao"], dados["valor"])

class ControleGastos:
    def __init__(self, arquivo="gastos.json"):
        self.arquivo = arquivo
        self.gastos = []
        self.carregar()

    def __str__(self):
        if not self.gastos:
            return "Nenhum gasto registrado."
        return "\n".join(f"[{i}] {gasto}" for i, gasto in enumerate(self.gastos))

    def carregar(self):
        try:
            with open(self.arquivo, "r", encoding="utf-8") as f:
                dados = json.load(f)
                self.gastos = [Gasto.from_dict(item) for item in dados]
        except FileNotFoundError:
            self.gastos = []
        except json.JSONDecodeError as erro:
            os.replace(self.arquivo, f"{self.arquivo}.bak")
            self.gastos = []
            raise ValueError(
                f"O arquivo '{self.arquivo}' estava corrompido. "
                f"Um backup foi salvo como '{self.arquivo}.bak'."
            ) from erro

    def salvar(self):
        dados = [gasto.to_dict() for gasto in self.gastos]
        with open(self.arquivo, "w", encoding="utf-8") as f:
            json.dump(dados, f, indent=4, ensure_ascii=False)

    def adicionar_gasto(self, categoria: Categorias | str, descricao: str, valor: float):
        novo_gasto = Gasto(categoria, descricao, valor)
        self.gastos.append(novo_gasto)
        self.salvar()
        ##return novo_gasto

    def editar(self, indice, nv_categoria, nv_descricao, nv_valor):
        if 0 <= indice < len(self.gastos):
            if nv_categoria:
                self.gastos[indice].categoria = nv_categoria
            if nv_descricao:
                self.gastos[indice].descricao = nv_descricao
            if nv_valor:
                self.gastos[indice].valor = nv_valor
            self.salvar()
            return True
        else:
            print("Índice inválido.")
            return False

    def excluir(self, indice, nv_categoria, nv_descricao, nv_valor):
        if 0 <= indice < len(self.gastos):
            self.gastos.pop(indice)
            self.salvar()
            return True
        else:
            print("Índice inválido.")
            return False

    def visualizar_por_categoria(self, categoria):
        gastos_encontrados = []

        for gasto in self.gastos:
            if gasto.categoria == categoria:
                gastos_encontrados.append(gasto)
        if gastos_encontrados:
            print(f"Gastos na categoria '{categoria}':")
            for gasto in gastos_encontrados:
                print(gasto)
        else:
            print(f"Nenhum gasto encontrado na categoria '{categoria}'.")

    def visualizar_por_descricao(self, descricao):
        gastos_encontrados = []

        for gasto in self.gastos:
            if descricao.lower() in gasto.descricao.lower():
                gastos_encontrados.append(gasto)
        if gastos_encontrados:
            print(f"Gastos com descrição contendo '{descricao}':")
            for gasto in gastos_encontrados:
                print(gasto)
        else:
            print(f"Nenhum gasto encontrado com descrição contendo '{descricao}'.")

    def visualizar_por_valor(self, valor):
        gastos_encontrados = []

        for gasto in self.gastos:
            if gasto.valor == valor:
                gastos_encontrados.append(gasto)
        if gastos_encontrados:
            print(f"Gastos com valor igual a R${valor:.2f}:")
            for gasto in gastos_encontrados:
                print(gasto)
        else:
            print(f"Nenhum gasto encontrado com valor igual a R${valor:.2f}.")