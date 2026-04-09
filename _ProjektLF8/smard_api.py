import requests
import json
from datetime import datetime


class SmardApiClient:
    def __init__(self, base_url: str = "https://www.smard.de/app/chart_data"):
        self.base_url = base_url

    def get_power_data(self, filter_id: int, start_ts: int, resolution: str = "hour") -> dict:
        url = f"{self.base_url}/{filter_id}/4/{filter_id}/0/0/{start_ts}/{resolution}.json"

        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
        except requests.RequestException as ex:
            raise RuntimeError(f"Fehler beim Abrufen der SMARD-Daten: {ex}")

        try:
            return response.json()
        except json.JSONDecodeError:
            raise RuntimeError("Antwort von SMARD ist kein gültiges JSON")