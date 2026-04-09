from EnergyModel import EnergyModel
import EnergyAnalyzerView

class EnergyController:
    def __init__(self):
        self.model = EnergyModel()  
        self.view = EnergyAnalyzerView(controller=self)

    def onLoadData(self):
        self.model.fetchFromSMARD("2024-01-01", "2024-01-07")

        processed = self.model.getProcessedData()
        self.view.displayTable(processed)
 
        chart_data = {
            "labels": [e["datetime"] for e in processed],
            "values": [e["value"] for e in processed]
        }
        self.view.displayChart(chart_data)
        self.view.updateStatusBar("Data loaded.", isOnline=True)
