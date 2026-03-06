class Airport:
    def __init__(self, code, name):
        self._code = code          # 机场代码，如 "PEK"
        self._name = name
        self._flights = []          # 该机场管理的航班列表（出发航班）

    def add_flight(self, flight):
        self._flights.append(flight)

    def remove_flight(self, flight_no):
        self._flights = [f for f in self._flights if f.flight_no != flight_no]

    def find_flight(self, flight_no):
        for f in self._flights:
            if f.flight_no == flight_no:
                return f
        return None

    def get_flights_by_destination(self, dest):
        return [f for f in self._flights if f.destination == dest]

    def get_all_flights(self):
        return self._flights.copy()

    @property
    def code(self):
        return self._code

    @property
    def name(self):
        return self._name