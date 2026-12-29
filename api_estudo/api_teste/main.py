"""
    configuração do ambiente virtual
    python3 -m venv .venv
    source .venv/bin/activate
    pip install requests

    para sair do ambiente virtual
    deactivate

    para voltar ao ambiente virtual
    source .venv/bin/activate
    pip freeze > requirements.txt
    pip install -r requirements.txt
"""

"""
    atributos mais utilizados da resposta
    resposta.status_code -> código de status HTTP
    resposta.ok -> True se o código de status for 200, False caso contrário
    resposta.reason -> motivo do status HTTP
    resposta.headers -> cabeçalhos da resposta HTTP
    resposta.json() -> converte o corpo da resposta em um objeto Python (dicionário)
    resposta.text -> corpo da resposta em formato de texto
    resposta.content -> corpo da resposta em formato binário
    resposta.url -> URL da requisição
    resposta.request -> objeto da requisição HTTP

    preciso aprender o que é o headers e o content de uma requisição HTTP.
"""

import requests

## Exercicio 1
## Busque todos os usuários em https://jsonplaceholder.typicode.com/users
## Mostre quantos são e o nome dos 3 primeiros.

resposta = requests.get("https://jsonplaceholder.typicode.com/users")

usuarios = resposta.json()
print(f"Quantidade de usuarios: {len(usuarios)}")

i = 0
for user in usuarios:
    i += 1
    print(user["name"])

    if i == 3:
        break

## mais idiomatico com fatiamento de lista
for user in usuarios[:3]:
    print(user["name"])

print("---"*20)

## Exercicio 2
## Usando params, busque em https://jsonplaceholder.typicode.com/todos
## as tarefas concluídas do usuário 1 (userId=1 e completed=true). Mostre a URL final e quantas tarefas vieram.

resposta = requests.get(
    "https://jsonplaceholder.typicode.com/todos",
    params={"userId": 1, "completed": "true"},
    timeout=10,
)
print(resposta.url)
tarefas = resposta.json()
print(f"Quantidade de tarefas: {len(tarefas)}")

print("---"*20)

## Exercicio 3
## Crie um post em https://jsonplaceholder.typicode.com/posts 
## com título, corpo e userId=7, enviando JSON. Mostre o status code e o id retornado.

resposta = requests.post(
    "https://jsonplaceholder.typicode.com/posts",
    json={
        "title": "Meu novo post",
        "body": "Este é o conteúdo do meu novo post.",
        "userId": 7
    },
    timeout=10
)
print(f"Status code: {resposta.status_code}")
print(f"ID retornado: {resposta.json()['id']}")

print("---"*20)

## Exercicio 4
## Escreva uma função buscar_json(url) que devolva o JSON da resposta ou None
## em caso de erro, imprimindo uma mensagem diferente para erro HTTP, timeout e falha de conexão.
## Teste com uma URL válida, com https://httpbin.org/status/404 e com um domínio inexistente.

def buscar_json(url, **kwargs):
    try:
        resposta = requests.get(url, timeout=(3, 10), **kwargs)
        resposta.raise_for_status()
        return resposta.json()
    except requests.exceptions.HTTPError as erro:
        print(f"A API respondeu com erro {erro.response.status_code}")
    except requests.exceptions.Timeout:
        print("A API demorou demais para responder")
    except requests.exceptions.ConnectionError:
        print("Não foi possível conectar (DNS, rede ou servidor fora do ar)")
    except requests.exceptions.RequestException as erro:
        print(f"Falha inesperada na requisição: {erro}")
    return None

print(buscar_json("https://jsonplaceholder.typicode.com/todos/1"))
print(buscar_json("https://httpbin.org/status/500"))
print(buscar_json("https://api-que-nao-existe-xyz123.com.br"))

print("---"*20)

## Exercicio 5
## Usando uma Session, defina o cabeçalho Authorization: Bearer abc123 uma única vez 
## e faça duas chamadas a https://httpbin.org/bearer
## mostrando o status e o token recebido pelo servidor.
with requests.Session() as sessao:
    sessao.headers["Authorization"] = "Bearer abc123"
    for _ in range(2):
        resposta = sessao.get("https://httpbin.org/bearer", timeout=10)
        print(resposta.status_code, resposta.json()["token"])
