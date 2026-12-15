import sys 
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
    try: 
        dados_dict = consulta_api(sys.argv[1],sys.argv[2])
        texto_dict = formata_temperatura(dados_dict)
        impressao = imprime_resultado(texto_dict)
    except requests.exceptions.RequestException as e: 
        print(f"Ocorreu um erro de requisição da API: {e}\n")
        
        

