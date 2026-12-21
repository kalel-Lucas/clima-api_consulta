import argparse
import requests 

def cria_parser(): 
    parser = argparse.ArgumentParser(description="Insira as coordenadas geográficas para uma API de clima que retorna a temperatura atual")
    parser.add_argument("--lat", help="Referente à latitude geográfica de uma entrada de texto", required=True, type=float)
    parser.add_argument("--lon", help="Referente à longitude geográfica de uma entrada de texto", required=True, type=float)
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
        dados_usuario = cria_parser()
        dados_dict = consulta_api(dados_usuario.lat,dados_usuario.lon)
        texto_dict = formata_temperatura(dados_dict)
        imprime_resultado(texto_dict)
    except requests.exceptions.RequestException as e: 
        print(f"Ocorreu um erro de requisição da API: {e}\n")
        
        

