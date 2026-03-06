from flight import Flight
from heap_sort import heap_sort_by_time  

class Scheduler:
    def __init__(self, airport):
        self._airport = airport

    def sort_flights_by_time(self):
        """返回按计划时间排序的航班列表（使用堆排序）"""
        flights = self._airport.get_all_flights()
        # 使用堆排序
        sorted_flights = heap_sort_by_time(flights)  # 自定义比较函数
        return sorted_flights

    def detect_conflicts(self, runway_count=1):
        """检测同一跑道是否有多个航班在同一时间（前后30分钟内）冲突"""
        sorted_flights = self.sort_flights_by_time()
        conflicts = []
        for i in range(len(sorted_flights)-1):
            current = sorted_flights[i]
            next_flight = sorted_flights[i+1]
            time_diff = (next_flight.scheduled_time - current.scheduled_time).total_seconds() / 60
            if time_diff < 30:  # 假设同一跑道需要间隔30分钟
                conflicts.append((current, next_flight))
        return conflicts

    def schedule_flight(self, flight, runway_available_time):
        """尝试将航班安排到指定时间，检测冲突，返回是否成功"""
        for f in self._airport.get_all_flights():
            if abs((f.scheduled_time - flight.scheduled_time).total_seconds()) < 30*60:
                return False
        self._airport.add_flight(flight)
        return True