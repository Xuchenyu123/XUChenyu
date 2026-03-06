# heap.py
from datetime import datetime
from typing import List, Callable, Any

class MaxHeap:
    """通用最大堆实现，支持自定义比较函数"""
    def __init__(self, data=None, key=lambda x: x):
        """
        data: 初始数据列表
        key: 从元素中提取比较键的函数，默认为元素本身
        """
        self._key = key
        self._heap = []
        if data:
            self._heap = data[:]
            self._build_heap()

    def _build_heap(self):
        """从最后一个非叶子节点开始向下调整"""
        n = len(self._heap)
        for i in range(n // 2 - 1, -1, -1):
            self._sift_down(i, n)

    def _sift_down(self, idx, heap_size):
        """向下调整"""
        largest = idx
        left = 2 * idx + 1
        right = 2 * idx + 2
        if left < heap_size and self._key(self._heap[left]) > self._key(self._heap[largest]):
            largest = left
        if right < heap_size and self._key(self._heap[right]) > self._key(self._heap[largest]):
            largest = right
        if largest != idx:
            self._heap[idx], self._heap[largest] = self._heap[largest], self._heap[idx]
            self._sift_down(largest, heap_size)

    def insert(self, value):
        """插入元素"""
        self._heap.append(value)
        idx = len(self._heap) - 1
        parent = (idx - 1) // 2
        while idx > 0 and self._key(self._heap[idx]) > self._key(self._heap[parent]):
            self._heap[idx], self._heap[parent] = self._heap[parent], self._heap[idx]
            idx = parent
            parent = (idx - 1) // 2

    def extract_max(self):
        """移除并返回最大值"""
        if not self._heap:
            raise IndexError("Heap is empty")
        max_val = self._heap[0]
        self._heap[0] = self._heap[-1]
        self._heap.pop()
        if self._heap:
            self._sift_down(0, len(self._heap))
        return max_val

    def peek(self):
        return self._heap[0] if self._heap else None

    def size(self):
        return len(self._heap)

    def is_empty(self):
        return len(self._heap) == 0


def heap_sort(arr: List[Any], key: Callable = lambda x: x, reverse: bool = False) -> List[Any]:
    """
    通用堆排序函数
    arr: 待排序列表
    key: 提取比较键的函数
    reverse: 是否降序，默认升序
    """
    if reverse:
        # 如果降序，我们可以使用最大堆然后反转结果，或者直接使用最小堆
        heap = MaxHeap(arr, key)
    else:
        # 升序：使用最大堆，然后反转结果
        heap = MaxHeap(arr, key)
    result = []
    while not heap.is_empty():
        result.append(heap.extract_max())
    if not reverse:
        result.reverse()
    return result


def heap_sort_by_time(flights):
    """
    专门为航班列表按计划时间排序的函数
    返回按 scheduled_time 升序排列的新列表
    """
    return heap_sort(flights, key=lambda f: f.scheduled_time, reverse=False)


# 简单测试（仅在直接运行此文件时执行）
if __name__ == "__main__":
    # 创建一些测试对象，这里为了测试简单，使用整数列表
    test_data = [4, 10, 3, 5, 1]
    sorted_data = heap_sort(test_data)
    print("升序排序:", sorted_data)  # 应输出 [1, 3, 4, 5, 10]

    test_data2 = [{'time': 100}, {'time': 50}, {'time': 200}]
    sorted_data2 = heap_sort(test_data2, key=lambda x: x['time'])
    print("按'time'键排序:", [d['time'] for d in sorted_data2])  # 应输出 [50, 100, 200]

    # 测试航班排序的示例（需要 Flight 类，这里用模拟对象演示）
    class MockFlight:
        def __init__(self, no, time):
            self.flight_no = no
            self.scheduled_time = time
        def __repr__(self):
            return f"Flight({self.flight_no}, {self.scheduled_time})"

    from datetime import datetime
    flights = [
        MockFlight("CA1234", datetime(2026, 3, 15, 10, 30)),
        MockFlight("MU5678", datetime(2026, 3, 15, 11, 0)),
        MockFlight("CZ9999", datetime(2026, 3, 15, 9, 45)),
        MockFlight("HU7890", datetime(2026, 3, 15, 10, 15)),
    ]
    sorted_flights = heap_sort_by_time(flights)
    print("按时间排序的航班:")
    for f in sorted_flights:
        print(f"  {f.flight_no}: {f.scheduled_time.strftime('%H:%M')}")