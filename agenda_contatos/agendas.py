import json
import os

class Contato:
    def __init__(self, nome, telefone, email):
        self.nome = nome
        self.telefone = telefone
        self.email = email

    def __str__(self):
        return f"Nome: {self.nome} | Tel: {self.telefone} | E-mail: {self.email}"

    def to_dict(self):
        return {
            "nome": self.nome,
            "telefone": self.telefone,
            "email": self.email
        }

    # chamar direto, sem criar instancia
    @classmethod
    def from_dict(cls, dados):
        return cls(dados["nome"], dados["telefone"], dados["email"])

class Agenda:
    def __init__(self, arquivo="contatos.json"):
        self.arquivo = arquivo
        self.contatos = []
        self.carregar()

    # metodo especial
    def __str__(self):
        if not self.contatos:
            return "Nenhum contato cadastrado."
        return "\n".join(str(contato) for contato in self.contatos)

    def carregar(self):
        try:
            with open(self.arquivo, "r", encoding="utf-8") as f:
                dados = json.load(f)
                self.contatos = [Contato.from_dict(item) for item in dados]
        except FileNotFoundError:
            self.contatos = []
        except json.JSONDecodeError as erro:
            os.replace(self.arquivo, f"{self.arquivo}.bak")
            self.contatos = []
            raise ValueError(
                f"O arquivo '{self.arquivo}' estava corrompido. "
                f"Um backup foi salvo como '{self.arquivo}.bak'."
            ) from erro

    def salvar(self):
        dados = [contato.to_dict() for contato in self.contatos]
        with open(self.arquivo, "w", encoding="utf-8") as f:
            json.dump(dados, f, indent=4, ensure_ascii=False)

    def adicionar(self, nome, telefone, email):
        novo_contato = Contato(nome, telefone, email)
        self.contatos.append(novo_contato)
        self.salvar()
        return novo_contato

    def buscar(self, termo):
        termo = termo.lower()
        return [
            contato for contato in self.contatos
            if termo in contato.nome.lower()
        ]

    def editar(self, nome, novo_telefone=None, novo_email=None):
        for contato in self.contatos:
            if contato.nome.lower() == nome.lower():
                if novo_telefone:
                    contato.telefone = novo_telefone
                if novo_email:
                    contato.email = novo_email
                self.salvar()
                return True
        return False

    def excluir(self, nome):
        for i, contato in enumerate(self.contatos):
            if contato.nome.lower() == nome.lower():
                self.contatos.pop(i)
                self.salvar()
                return True
        return False

    # implementado por mim
    def carregar_dados(self, nome_arquivo):  
            try:
                with open(nome_arquivo, "r", encoding="utf-8") as f:
                    dados = json.load(f)
                    self.contatos = [Contato.from_dict(item) for item in dados]
                    self.salvar()
                    return True
            except FileNotFoundError:
                return False
                  
    def ordenar(self, reverso):
        return sorted(
            self.contatos,
            key=lambda contato: contato.nome.casefold(),  # extrai o campo em minúsculas só para comparar
            reverse=reverso,
        )
            


