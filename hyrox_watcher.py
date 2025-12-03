import requests
from datetime import datetime

# === À REMPLIR ===
EVENT_URL = "https://register.hyrox.com/event/hyrox-paris-grand-palais-2026"  # URL exacte quand elle sort
DISCORD_WEBHOOK = "https://discord.com/api/webhooks/..."  # Colle ton webhook ici (voir étape 3)

def send_alert(message):
    if DISCORD_WEBHOOK:
        requests.post(DISCORD_WEBHOOK, json={"content": f"@everyone {message}"})

def check_places():
    try:
        r = requests.get(EVENT_URL, headers={"User-Agent": "Mozilla/5.0"}, timeout=10)
        text = r.text.lower()
        if any(x in text for x in ["buy ticket", "register now", "inscription", "tickets available"]):
            return True
        if any(x in text for x in ["sold out", "complet", "épuisé", "no tickets"]):
            return False
        return "incertain"
    except:
        return False

print(f"[{datetime.now()}] Check Hyrox…")
if check_places() == True:
    send_alert(f"🔥 PLACES HYROX DISPO MAINTENANT !! 🔥\n{EVENT_URL}")
    print("ALERTE ENVOYÉE")
else:
    print("Pas encore dispo")
