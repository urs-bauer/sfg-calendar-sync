
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import requests
import sys

# -------------------------------
# ntfy Konfiguration
# -------------------------------

NTFY_URL = "https://ntfy.sh/sfg1931-heimspiele"

MESSAGE = "Der Spielplan der Heimspiele hat sich geändert! ⚽"

# -------------------------------
# Push-Nachricht versenden
# -------------------------------

try:
    response = requests.post(
        NTFY_URL,
        data=MESSAGE.encode(encoding="utf-8"),
        timeout=30
    )

    response.raise_for_status()

    print("ntfy Push-Nachricht erfolgreich versendet!")

except requests.RequestException as e:
    print(f"Fehler beim Versenden der ntfy Nachricht: {e}")
    sys.exit(1)

