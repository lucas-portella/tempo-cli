
import os
import time
import getpass
import requests
import geocoder
from dotenv import load_dotenv
from typing import Optional, Tuple

# Carrega as variáveis do arquivo .env
load_dotenv()

# Lê a chave da API do ambiente
API_KEY = os.getenv("OPENWEATHER_API_KEY")


def mensagem_saudacao() -> None:
    """Exibe uma saudação com base na hora do dia."""
    usuario = getpass.getuser()
    hora = time.localtime().tm_hour

    if hora >= 18:
        saudacao = "Boa noite"
    elif hora >= 12:
        saudacao = "Boa tarde"
    else:
        saudacao = "Bom dia"

    print(f"{saudacao}, {usuario}!")


def obter_localizacao_atual() -> Optional[Tuple[float, float]]:
    """Retorna latitude e longitude com base no IP da máquina."""
    try:
        g = geocoder.ip('me')
        if g.latlng:
            return tuple(g.latlng)
        else:
            print("⚠️ Localização não encontrada.")
    except Exception as e:
        print(f"Erro ao obter localização: {e}")
    return None


def kelvin_para_celsius(k: float) -> float:
    """Converte temperatura de Kelvin para Celsius."""
    return k - 273.15


def obter_clima(lat: float, lon: float) -> Optional[dict]:
    """Faz a requisição à API do OpenWeather e retorna os dados de clima."""
    if not API_KEY:
        print("❌ API Key não encontrada. Verifique seu arquivo .env.")
        return None

    url = (
        f"https://api.openweathermap.org/data/2.5/weather"
        f"?lat={lat}&lon={lon}&appid={API_KEY}&lang=pt_br"
    )

    try:
        resposta = requests.get(url, timeout=5)
        resposta.raise_for_status()
        return resposta.json()
    except requests.RequestException as e:
        print(f"Erro ao acessar a API do tempo: {e}")
        return None


def exibir_informacoes_do_tempo() -> None:
    """Exibe a previsão do tempo com base na localização atual."""
    localizacao = obter_localizacao_atual()
    if not localizacao:
        return

    lat, lon = localizacao
    dados = obter_clima(lat, lon)
    if not dados:
        return

    try:
        cidade = dados.get("name", "Local desconhecido")
        pais = dados.get("sys", {}).get("country", "")
        clima = dados.get("main", {})
        temp = kelvin_para_celsius(clima["temp"])
        temp_min = kelvin_para_celsius(clima["temp_min"])
        temp_max = kelvin_para_celsius(clima["temp_max"])

        print(f"\n📍 Local: {cidade}, {pais}")
        print(f"🌡️ Temperatura atual: {temp:.1f}°C")
        print(f"🔻 Mínima: {temp_min:.1f}°C")
        print(f"🔺 Máxima: {temp_max:.1f}°C")

    except KeyError as e:
        print(f"Erro ao processar dados da API: campo ausente {e}")


if __name__ == "__main__":
    mensagem_saudacao()
    exibir_informacoes_do_tempo()
