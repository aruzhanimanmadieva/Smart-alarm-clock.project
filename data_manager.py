#  DATA MANAGER
import json
class DataManager:

    FILE_NAME = "data.json"

    @staticmethod
    def load_data():

        try:
            with open(DataManager.FILE_NAME, "r") as file:
                return json.load(file)

        except FileNotFoundError:
            return {
                "wins": 0,
                "alarms_used": 0,
                "best_score": 0
            }

        except json.JSONDecodeError:
            return {
                "wins": 0,
                "alarms_used": 0,
                "best_score": 0
            }

    @staticmethod
    def save_data(data):

        with open(DataManager.FILE_NAME, "w") as file:
            json.dump(data, file, indent=4)
