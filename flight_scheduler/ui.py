from flight import DomesticFlight, InternationalFlight
from datetime import datetime
class ConsoleUI:
    def show_menu(self):
        print("\n=== Flight Scheduler Menu ===")
        print("1. Add Flight")
        print("2. List All Flights")
        print("3. Search Flight")
        print("4. Sort Flights by Time")
        print("5. Detect Conflicts")
        print("6. Exit")
        return input("Enter your choice: ")

    def get_flight_info(self):
        flight_no = input("Flight number: ")
        origin = input("Origin airport code: ").upper()
        dest = input("Destination airport code: ").upper()
        year = int(input("Year (YYYY): "))
        month = int(input("Month (MM): "))
        day = int(input("Day (DD): "))
        hour = int(input("Hour (0-23): "))
        minute = int(input("Minute (0-59): "))
        scheduled_time = datetime(year, month, day, hour, minute)
        # 简单判断是国内还是国际（可根据目的地代码判断）
        if dest.startswith('Z') or origin.startswith('Z'):  # 中国国内机场代码以Z开头
            return DomesticFlight(flight_no, origin, dest, scheduled_time)
        else:
            return InternationalFlight(flight_no, origin, dest, scheduled_time)

    def display_flights(self, flights):
        if not flights:
            print("No flights.")
        for f in flights:
            print(f.display_info())

    def show_message(self, msg):
        print(msg)