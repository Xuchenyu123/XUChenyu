from abc import ABC, abstractmethod
import json
from flight import Flight, DomesticFlight, InternationalFlight

class DataManager(ABC):
    @abstractmethod
    def save(self, flights):
        pass

    @abstractmethod
    def load(self):
        pass


class JsonDataManager(DataManager):
    def __init__(self, filename):
        self._filename = filename

    def save(self, flights):
        data = [f.to_dict() for f in flights]
        with open(self._filename, 'w') as f:
            json.dump(data, f, indent=2)

    def load(self):
        try:
            with open(self._filename, 'r') as f:
                data = json.load(f)
        except FileNotFoundError:
            return []
        flights = []
        for item in data:
            # 根据是否有 passport_required 字段判断是国际航班还是国内航班
            if "passport_required" in item:
                flights.append(InternationalFlight.from_dict(item))
            elif "id_required" in item:
                flights.append(DomesticFlight.from_dict(item))
            else:
                flights.append(Flight.from_dict(item))
        return flights