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

import requests

url = "https://api.open-meteo.com/v1/forecast"
params = {
    "latitude": -20.5386,
    "longitude": -47.4008,
    "current_weather": True
}

resposta = requests.get(url, params=params)
dados = resposta.json()
print(dados)
