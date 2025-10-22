import requests
from datetime import datetime
import pyttsx3

API_KEY = "90448d1554fc676723f1e2e1c0f21bad"
CIUDAD = "Puerto Ayora,EC"

url = f"https://api.openweathermap.org/data/2.5/weather?q={CIUDAD}&appid={API_KEY}&lang=es&units=metric"

try:
    res = requests.get(url)
    res.raise_for_status()
    datos = res.json()
    
    temp = round(datos["main"]["temp"])
    humedad = datos["main"]["humidity"]
    presion = datos["main"]["pressure"]
    cielo = datos["weather"][0]["description"]
    viento = datos["wind"]["speed"]
    
    ahora = datetime.now()
    hora = ahora.strftime("%H:%M")
    fecha = ahora.strftime("%d de %B de %Y")
    
    boletin = f"""
INFORME METEOROLÓGICO AUTOMATIZADO
{CIUDAD.upper()}
TRANSMITIDO POR GABSYS, CANAL VEINTIUNO
EMISIÓN: {hora} HORAS, HORA LOCAL
FECHA: {fecha.upper()}

CONDICIONES ACTUALES
Temperatura: {temp} grados Celsius.
Cielo: {cielo}.
Viento: {viento} metros por segundo.
Humedad relativa: {humedad} por ciento.
Presión atmosférica: {presion} hPa.

FIN DEL INFORME
"""

    with open("boletin.txt", "w", encoding="utf-8") as f:
        f.write(boletin)

    tts = pyttsx3.init()
    tts.setProperty("rate", 140)
    tts.setProperty("volume", 1.0)

    voces = tts.getProperty('voices')
    print("Voces disponibles:")
    for i, voz in enumerate(voces):
        print(f"{i}: {voz.name}")

    indice = int(input("Elige el número de la voz que quieres usar: "))
    if 0 <= indice < len(voces):
        tts.setProperty('voice', voces[indice].id)
    else:
        print("Índice inválido, usando voz por defecto.")

    tts.save_to_file(boletin, "boletin.wav")
    tts.runAndWait()

    print("✅ Boletín generado y guardado como 'boletin.wav' y 'boletin.txt'")

except requests.RequestException as e:
    print("❌ Error al consultar la API:", e)
except Exception as e:
    print("❌ Error inesperado:", e)
