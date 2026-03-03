from machine import Pin
import dht
import network
import ujson
import urequests
import time

dht = dht.DHT11(Pin(5))
relayLamp = Pin(19, Pin.OUT)

#relayLamp.on() 
temp = 0
hum = 0
# === Configuration Wi-Fi ===
SSID = 'null'
PASSWORD = 'yahya123'

# === Adresse de ton backend (remplace par IP locale de ton PC) ===
SERVER_ADDRESS = "http://192.168.10.205:5000/home/update/680b9b0681de4ac02d93861a"  # ← adapte ici

def connect_wifi():
    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)
    if not wlan.isconnected():
        print("🔌 Connexion au Wi-Fi...")
        wlan.connect(SSID, PASSWORD)
        timeout = 10  # secondes d'attente max
        while not wlan.isconnected() and timeout > 0:
            time.sleep(1)
            timeout -= 1

    if wlan.isconnected():
        print("✅ Connecté au Wi-Fi:", wlan.ifconfig())
        return True
    else:
        print("❌ Échec de connexion Wi-Fi")
        return False
    
    
    
    
def getDht11():
    global temp, hum
    try :
        dht.measure()
        temp = dht.temperature()
        hum = dht.humidity()
    except :
        pass
    print(f'temperature = {temp}')
    print(f'humidity = {hum}')
    time.sleep(1)


def get_data_DB():
    try:
        print("📥 Récupération de la valeur 'relay' depuis le backend...")
        response = urequests.get("http://192.168.10.205:5000/home/getRelay/680b9b0681de4ac02d93861a")  # Requête GET pour obtenir la valeur 'relay'
        
        if response.status_code == 200:
            data = response.json()  # Analyser la réponse JSON
            relay_value = data['success']['relay']  # Extraire la valeur du relay
            print(f"Relay value received from backend: {relay_value}")

            # Mettre à jour l'état du relais local en fonction de la valeur récupérée
            if relay_value:
                relayLamp.on()
                print("Relay is ON.")
            else:
                relayLamp.off()
                print("Relay is OFF.")
        else:
            print("❌ Erreur lors de la récupération des données du backend.")
        
        response.close()
    except Exception as e:
        print("❌ Erreur lors de l'envoi de la requête GET:", e)
    
    
    
def send_data_DB():
    try:
        # Payload JSON avec les données spécifiques à mettre à jour
        payload = {
            
            "temperature": temp,
            "humidity": hum
        }

        headers = {
            "Content-Type": "application/json"
        }

        print("📤 Envoi des données vers le backend...")
        response = urequests.put("http://192.168.10.205:5000/home/update/680b9b0681de4ac02d93861a", data=ujson.dumps(payload), headers=headers)

        print("✅ Requête envoyée !")
        print("Code de réponse :", response.status_code)
        print("Texte réponse :", response.text)
        response.close()

    except Exception as e:
        print("❌ Erreur lors de l'envoi :", e)


# === Programme principal ===
if connect_wifi():
    while 1 :
        get_data_DB()
        getDht11()
        send_data_DB()
       


        