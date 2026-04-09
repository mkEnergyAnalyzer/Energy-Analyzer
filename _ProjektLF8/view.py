from __future__ import annotations
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from controller import Controller

from EnergyModel import EnergyModel


class EnergyAnalyzerView:
    def __init__(self, controller: Controller):
        self.controller = controller

    def display_energy_data(self, startDate: str, endDate: str):
        try:
            data = self.controller.get_energy_data(startDate, endDate)
            print(f"Energy data from {startDate} to {endDate}:")
            for entry in data:
                timestamp = entry['timestamp']
                value = entry['value']
                print(f"{timestamp}: {value} MW")
        except Exception as e:
            print(f"Error fetching energy data: {e}")