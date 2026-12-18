import json
from enum import StrEnum, auto

class Categorias(StrEnum):
    ALIMENTACAO = auto()
    TRANSPORTE = auto()
    FAMILIA = auto()
    PRESENTE = auto()

class Gasto:
    ## tipagem fixa
    def __init__(self, categoria: Categorias | str, descricao: str, valor: float):
        self.categoria: Categorias = Categorias(categoria)
        self.descricao: str = descricao
        self.valor: float = valor
        
    def __str__(self):
        return f"Categoria: {self.categoria}, Descrição: {self.descricao}, Valor: R${self.valor:.2f}"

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
        return "\n".join(str(gasto) for gasto in self.gastos)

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
        return novo_gasto


