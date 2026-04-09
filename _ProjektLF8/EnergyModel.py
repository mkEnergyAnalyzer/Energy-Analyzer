import json
import os
from datetime import datetime
from smard_api import SmardApiClient


class EnergyModel:
    def __init__(self, cachePath: str = "cache.json", apiBaseUrl: str = "https://www.smard.de/app/chart_data"):
        self.energyData: dict = {}
        self.cachePath: str = cachePath
        self._client = SmardApiClient(base_url=apiBaseUrl)

    def fetchFromSMARD(self, startDate: str, endDate: str, filter_id: int = 410):
        start_ts = int(datetime.strptime(startDate, "%Y-%m-%d").timestamp() * 1000)
        end_ts = int(datetime.strptime(endDate, "%Y-%m-%d").timestamp() * 1000)

        if os.path.exists(self.cachePath):
            self.loadFromJson(self.cachePath)
            if self.energyData.get("startDate") == startDate and self.energyData.get("endDate") == endDate:
                return self.energyData

        raw = self._client.get_power_data(filter_id=filter_id, start_ts=start_ts)
        self.energyData = {
            "startDate": startDate,
            "endDate": endDate,
            "series": [
                {"timestamp": ts, "value": val}
                for ts, val in raw.get("series", [])
                if val is not None and start_ts <= ts <= end_ts
            ]
        }

        self.saveToJson(self.cachePath)
        return self.energyData

    def convertUnixTimestamp(self, timestamp: int) -> str:
        return datetime.fromtimestamp(timestamp / 1000).strftime("%Y-%m-%d %H:%M:%S")

    def saveToJson(self, filepath: str):
        with open(filepath, "w") as f:
            json.dump(self.energyData, f, indent=2)

    def loadFromJson(self, filepath: str):
        with open(filepath, "r") as f:
            self.energyData = json.load(f)

    def calculateStatistics(self) -> dict:
        values = [e["value"] for e in self.energyData.get("series", []) if e["value"] is not None]
        if not values:
            return {}
        return {
            "min": min(values),
            "max": max(values),
            "average": sum(values) / len(values),
            "count": len(values)
        }

    def validateData(self, data: dict) -> bool:
        if not isinstance(data, dict):
            return False
        if "series" not in data:
            return False
        if not isinstance(data["series"], list):
            return False
        return True

    def getProcessedData(self) -> list:
        return [
            {
                "datetime": self.convertUnixTimestamp(e["timestamp"]),
                "value": e["value"]
            }
            for e in self.energyData.get("series", [])
        ]