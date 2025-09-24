import requests


print("insira seu cep!!")
cep = input()
url = f"https://viacep.com.br/ws/{cep}/json/"

def analisar_url():
    resp = requests.get(url)
    analysis_id = resp.json()
    bairro = analysis_id["bairro"]
    cidade = analysis_id["localidade"]
    print(f"sua cidade é: {cidade}, e seu bairro: {bairro}")

    

analisar_url()