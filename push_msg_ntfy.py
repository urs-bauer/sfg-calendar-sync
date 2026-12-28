
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import requests
import sys

from datetime import datetime

# -------------------------------
# ntfy Konfiguration
# -------------------------------

NTFY_URL = "https://ntfy.sh/sfg1931-heimspiele"

MESSAGE = (
    "Der Spielplan der Heimspiele in der Steingrube hat sich geändert! ⚽\n"
    f"Zeitpunkt: {datetime.now().strftime('%d.%m.%Y %H:%M:%S')}"
)

HEADERS = {
    "Title": "SFG Info",
    "Priority": "3",
    #"Delay": "10s",
    "Tags": "soccer"
}
    
# -------------------------------
# Push-Nachricht versenden
# -------------------------------

try:
    response = requests.post(
        NTFY_URL,
        data=MESSAGE.encode(encoding="utf-8"),
        headers=HEADERS,
        timeout=30
    )

    response.raise_for_status()

    print("ntfy Push-Nachricht erfolgreich versendet!")

except requests.RequestException as e:
    print(f"Fehler beim Versenden der ntfy Nachricht: {e}")
    sys.exit(1)
