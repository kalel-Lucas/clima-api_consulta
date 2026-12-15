import argparse
import requests 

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
    parser = argparse.ArgumentParser(description="Recebe suas coordenadas geográficas e retorna a temperatura local")
    parser.add_argument("--lat", help="Argumento referente á latitude geográfica", type=float, required=True)
    parser.add_argument("--lon", help="Argumento referente á longitude geográfica", type=float, required=True)
    lat_var = parser.parse_args().lat
    lon_var = parser.parse_args().lon
    try: 
        dados_dict = consulta_api(lat_var,lon_var)
        texto_dict = formata_temperatura(dados_dict)
        impressao = imprime_resultado(texto_dict)
    except requests.exceptions.RequestException as e: 
        print(f"Ocorreu um erro de requisição da API: {e}\n")
        
        

