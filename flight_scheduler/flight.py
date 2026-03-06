from datetime import datetime

class Flight:
    def __init__(self, flight_no, origin, destination, scheduled_time, gate=None):
        self._flight_no = flight_no          # 航班号
        self._origin = origin                # 起飞机场代码
        self._destination = destination      # 目的机场代码
        self._scheduled_time = scheduled_time  # datetime 对象，计划时间
        self._actual_time = None              # 实际时间
        self._gate = gate                     # 登机口
        self._status = "On Time"              # 状态：On Time, Delayed, Cancelled, Departed, Arrived

    # 属性封装
    @property
    def flight_no(self):
        return self._flight_no

    @property
    def origin(self):
        return self._origin

    @property
    def destination(self):
        return self._destination

    @property
    def scheduled_time(self):
        return self._scheduled_time

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, new_status):
        valid_statuses = ["On Time", "Delayed", "Cancelled", "Departed", "Arrived"]
        if new_status in valid_statuses:
            self._status = new_status
        else:
            raise ValueError(f"Invalid status: {new_status}")

    def delay(self, minutes):
        """延误指定分钟"""
        self._scheduled_time = self._scheduled_time.replace(minute=self._scheduled_time.minute + minutes)
        self._status = "Delayed"

    def display_info(self):
        """显示航班信息（可被子类重写）"""
        return (f"Flight {self._flight_no}: {self._origin} -> {self._destination}, "
                f"Scheduled: {self._scheduled_time.strftime('%Y-%m-%d %H:%M')}, Status: {self._status}")

    def to_dict(self):
        """将对象转为字典，便于存储"""
        return {
            "flight_no": self._flight_no,
            "origin": self._origin,
            "destination": self._destination,
            "scheduled_time": self._scheduled_time.isoformat(),
            "gate": self._gate,
            "status": self._status
        }

    @classmethod
    def from_dict(cls, data):
        """从字典创建航班对象（类方法）"""
        flight = cls(
            flight_no=data["flight_no"],
            origin=data["origin"],
            destination=data["destination"],
            scheduled_time=datetime.fromisoformat(data["scheduled_time"]),
            gate=data.get("gate")
        )
        flight._status = data.get("status", "On Time")
        return flight


class DomesticFlight(Flight):
    """国内航班（继承）"""
    def __init__(self, flight_no, origin, destination, scheduled_time, gate=None, id_required=False):
        super().__init__(flight_no, origin, destination, scheduled_time, gate)
        self._id_required = id_required      # 是否需要身份证

    def display_info(self):
        """重写父类方法（多态）"""
        base_info = super().display_info()
        id_req = "ID required" if self._id_required else "No ID required"
        return f"{base_info} [Domestic, {id_req}]"


class InternationalFlight(Flight):
    """国际航班（继承）"""
    def __init__(self, flight_no, origin, destination, scheduled_time, gate=None, passport_required=True):
        super().__init__(flight_no, origin, destination, scheduled_time, gate)
        self._passport_required = passport_required

    def display_info(self):
        base_info = super().display_info()
        passport = "Passport required" if self._passport_required else "No passport required"
        return f"{base_info} [International, {passport}]"