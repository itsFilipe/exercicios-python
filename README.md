# Estudos de Python

Repositório dedicado ao aprendizado de Python do zero (com foco nas diferenças em relação a C/C++).

## Roteiro de estudos

- [x] **Sintaxe básica:** variáveis, tipos, `print`, `input`, f-strings ([`basico.py`](basico.py))
- [x] **Controle de fluxo:** `if`, `elif`, `else`, `for`, `while`, `break`, `continue` ([`controle_fluxo.py`](controle_fluxo.py))
- [x] **Estruturas de dados:** `list`, `dict`, `set`, `tuple` ([`estruturas.py`](estruturas.py))
- [x] **Funções:** parâmetros, retorno múltiplo, `*args`, `**kwargs`, escopo ([`funcoes.py`](funcoes.py))
- [x] **Classes e OOP:** `__init__`, `self`, métodos, herança (`super()`), polimorfismo ([`oop.py`](oop.py))
- [x] **Arquivos e erros:** `with open(...)`, `try` / `except` ([`arquivos_erros.py`](arquivos_erros.py))
- [x] **Módulos e pacotes:** `import`, `pip`, `venv` ([`meu_modulo.py`](meu_modulo.py), [`usando_modulos.py`](usando_modulos.py))

---

## Notas sobre `venv` (Ambiente Virtual) e `pip`

### O que é e para que serve?
O `venv` é uma pasta isolada (geralmente `.venv/`) dentro de **cada projeto** que guarda uma instalação própria de bibliotecas Python (instaladas com `pip`).

- **Por projeto, não global:** cada projeto que usa bibliotecas externas tem sua própria `.venv/`.
- **Evita conflitos:** dois projetos podem usar versões diferentes da mesma biblioteca sem um quebrar o outro, e sem mexer no Python do sistema operacional (Linux).
- **Quando não precisa:** se o código usa apenas a biblioteca padrão do Python (`math`, `random`, `json`, etc.), não é necessário criar `.venv`.
- **No Git:** a pasta `.venv/` **não** vai para o GitHub (já está no `.gitignore`). No lugar dela, salvamos a lista de pacotes no `requirements.txt`.

### Comandos principais (Linux)

```bash
# 1. Criar o ambiente virtual na pasta do projeto
python3 -m venv .venv

# 2. Ativar o ambiente virtual
source .venv/bin/activate

# 3. Instalar bibliotecas externas
pip install nome_da_biblioteca

# 4. Salvar as dependências instaladas
pip freeze > requirements.txt

# (Para instalar as dependências em outro PC/pasta)
pip install -r requirements.txt

# 5. Desativar o ambiente virtual
deactivate
```

---

## Propostas de projetos para praticar

### 1. Gerenciador de Tarefas (To-Do no terminal)
- **O que faz:** menu em loop para adicionar tarefa, listar tarefas, marcar como concluída e remover tarefa.
- **O que pratica:** `while True`, `list`/`dict`, funções, `try`/`except` (para opções inválidas) e salvar/carregar tarefas em um arquivo `.txt` (ou `.json`) usando `with open`.

### 2. Agenda de Contatos (OOP + Módulos)
- **O que faz:** cadastrar, buscar por nome, editar telefone/e-mail e excluir contatos.
- **O que pratica:** classe `Contato` e classe `Agenda` em um módulo separado (`agenda.py`), importado por um `main.py`, com persistência em arquivo.

### 3. Controle de Gastos Pessoais
- **O que faz:** registrar despesas com descrição, valor (`float`) e categoria (`alimentação`, `transporte`, etc.), mostrando o total geral e o total por categoria.
- **O que pratica:** `dict` para somar gastos por categoria, formatação com f-strings (`:.2f`), tratamento de `ValueError` no input e leitura/escrita em arquivo.

### 4. Projeto com biblioteca externa (`venv` + `pip`)
- **O que faz:** criar um ambiente `.venv`, instalar uma biblioteca com `pip` e usar no código.
- **Ideias:**
  - Usar `requests` para consultar uma API pública (ex: buscar CEP no ViaCEP ou cotação de moedas).
  - Usar `rich` para deixar os menus e tabelas de um dos projetos acima coloridos no terminal.
