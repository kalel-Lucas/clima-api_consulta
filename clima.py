import argparse
import requests 
from excecoes import CidadeNaoEncontrada

def extrai_coordenadas(cidade):
    coords = []
    dados_cidade = requests.get("https://geocoding-api.open-meteo.com/v1/search", timeout=10, params={"name": cidade, "count": 1, "language": "pt"})
    dicionario_cidade = dados_cidade.json()
    if dicionario_cidade.get("results") == None: 
        raise CidadeNaoEncontrada("Cidade não encontrada ou inexistente!")
    coords.append(dicionario_cidade["results"][0]["latitude"])
    coords.append(dicionario_cidade["results"][0]["longitude"])
    return coords 


def cria_parser(): 
    parser = argparse.ArgumentParser(description="Insere a cidade buscada dentro do espaço de texto para o retorno da temperatura")
    parser.add_argument("--cidade", help="Argumento para preencher o nome da cidade requerida pelo usuário",required=True)
    return parser.parse_args()

def consulta_api(lat,lon): 
    dados_http = requests.get("https://api.open-meteo.com/v1/forecast", timeout = 10, params={"latitude": lat, "longitude": lon, "current": "temperature_2m", "timezone": "America/Sao_Paulo"})
    dados_http.raise_for_status()
    resposta = dados_http.json()
    return resposta 

def formata_temperatura(dicionario):
    return f"Temperatura atual: {dicionario['current']['temperature_2m']} {dicionario['current_units']['temperature_2m']}"

def imprime_resultado(texto):
    print(texto)

if __name__ == "__main__":
    try: 
        entrada_dados = cria_parser()
        coordenadas_cidade = extrai_coordenadas(entrada_dados.cidade)
        dados_dict = consulta_api(coordenadas_cidade[0],coordenadas_cidade[1])
        texto_dict = formata_temperatura(dados_dict)
        imprime_resultado(texto_dict)
    except CidadeNaoEncontrada as erro_cidade:
        print(f"Ocorreu algo inesperado: {erro_cidade}")
    except requests.exceptions.RequestException as erro_requests: 
        print(f"Ocorreu um erro de requisição da API: {erro_requests}\n")
        
        

