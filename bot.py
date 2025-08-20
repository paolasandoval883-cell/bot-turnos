import requests
import time
import telegram

# Configuración
TOKEN = "8435961443:AAF94UxUcyZKTAtJ7ZAqmHZakR-3_bIOgHc"
CHAT_ID = "8393390045"
URL = "https://www.citaconsular.es/es/hosteds/widgetdefault/298f7f17f58c0836448a99edecf16e66a/"
INTERVALO = 60  # segundos entre revisiones (puedes cambiarlo)

bot = telegram.Bot(token=TOKEN)

def hay_turnos():
    try:
        r = requests.get(URL, timeout=10)
        if "No hay citas disponibles" in r.text:
            return False
        else:
            return True
    except Exception as e:
        print("Error al revisar:", e)
        return False

def notificar(mensaje):
    bot.send_message(chat_id=CHAT_ID, text=mensaje)

if __name__ == "__main__":
    notificar("🤖 Bot iniciado: comenzando a buscar turnos...")
    while True:
        if hay_turnos():
            notificar("🚨 ¡Hay turnos disponibles en el consulado!")
        time.sleep(INTERVALO)
