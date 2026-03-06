# gui.py
import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from datetime import datetime
from airport import Airport
from scheduler import Scheduler
from data_manager import JsonDataManager
from flight import DomesticFlight, InternationalFlight

class FlightSchedulerApp:
    def delete_flight_dialog(self):
        flight_no = simpledialog.askstring("删除航班", "请输入要删除的航班号：")
        if flight_no:
           flight = self.airport.find_flight(flight_no)
           if flight:
            # 二次确认
              if messagebox.askyesno("确认删除", f"确定要删除航班 {flight_no} 吗？"):
                 self.airport.remove_flight(flight_no)
                 self.refresh_list()
                 messagebox.showinfo("成功", f"航班 {flight_no} 已删除")
           else:
                messagebox.showerror("错误", f"未找到航班号 {flight_no}")
    def __init__(self, root):
        self.root = root
        self.root.title("航班调度系统")
        self.root.geometry("800x500")

        # 加载机场和调度器
        self.airport = Airport("PEK", "北京首都国际机场")
        self.data_mgr = JsonDataManager("flights.json")
        for flight in self.data_mgr.load():
            self.airport.add_flight(flight)
        self.scheduler = Scheduler(self.airport)

        # 创建菜单栏
        menubar = tk.Menu(root)
        root.config(menu=menubar)
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="文件", menu=file_menu)
        file_menu.add_command(label="退出", command=root.quit)

        # 创建工具栏按钮
        toolbar = tk.Frame(root, bd=1, relief=tk.RAISED)
        toolbar.pack(side=tk.TOP, fill=tk.X)

        tk.Button(toolbar, text="添加航班", command=self.add_flight_dialog).pack(side=tk.LEFT, padx=2, pady=2)
        tk.Button(toolbar, text="刷新列表", command=self.refresh_list).pack(side=tk.LEFT, padx=2, pady=2)
        tk.Button(toolbar, text="按时间排序", command=self.sort_by_time).pack(side=tk.LEFT, padx=2, pady=2)
        tk.Button(toolbar, text="检测冲突", command=self.detect_conflicts).pack(side=tk.LEFT, padx=2, pady=2)
        tk.Button(toolbar, text="删除航班", command=self.delete_flight_dialog).pack(side=tk.LEFT, padx=2, pady=2)

        # 创建表格（Treeview）
        columns = ("航班号", "起飞机场", "目的机场", "计划时间", "状态", "类型")
        self.tree = ttk.Treeview(root, columns=columns, show="headings")
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=120)
        self.tree.pack(fill=tk.BOTH, expand=True)

        # 添加滚动条
        scrollbar = ttk.Scrollbar(root, orient=tk.VERTICAL, command=self.tree.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.tree.configure(yscrollcommand=scrollbar.set)

        # 加载初始数据
        self.refresh_list()

    def refresh_list(self):
        """刷新表格显示所有航班"""
        for row in self.tree.get_children():
            self.tree.delete(row)
        for flight in self.airport.get_all_flights():
            # 判断航班类型
            if isinstance(flight, InternationalFlight):
                ftype = "国际"
            elif isinstance(flight, DomesticFlight):
                ftype = "国内"
            else:
                ftype = "普通"
            self.tree.insert("", tk.END, values=(
                flight.flight_no,
                flight.origin,
                flight.destination,
                flight.scheduled_time.strftime("%Y-%m-%d %H:%M"),
                flight.status,
                ftype
            ))

    def add_flight_dialog(self):
        """弹出对话框输入航班信息"""
        dialog = tk.Toplevel(self.root)
        dialog.title("添加航班")
        dialog.geometry("300x350")

        tk.Label(dialog, text="航班号:").pack()
        entry_no = tk.Entry(dialog)
        entry_no.pack()

        tk.Label(dialog, text="起飞机场代码:").pack()
        entry_origin = tk.Entry(dialog)
        entry_origin.pack()

        tk.Label(dialog, text="目的机场代码:").pack()
        entry_dest = tk.Entry(dialog)
        entry_dest.pack()

        tk.Label(dialog, text="年份:").pack()
        entry_year = tk.Entry(dialog)
        entry_year.pack()

        tk.Label(dialog, text="月份:").pack()
        entry_month = tk.Entry(dialog)
        entry_month.pack()

        tk.Label(dialog, text="日期:").pack()
        entry_day = tk.Entry(dialog)
        entry_day.pack()

        tk.Label(dialog, text="小时:").pack()
        entry_hour = tk.Entry(dialog)
        entry_hour.pack()

        tk.Label(dialog, text="分钟:").pack()
        entry_min = tk.Entry(dialog)
        entry_min.pack()

        # 航班类型选择
        type_var = tk.StringVar(value="international")
        tk.Radiobutton(dialog, text="国际航班", variable=type_var, value="international").pack()
        tk.Radiobutton(dialog, text="国内航班", variable=type_var, value="domestic").pack()

        def submit():
            try:
                flight_no = entry_no.get().strip()
                origin = entry_origin.get().strip().upper()
                dest = entry_dest.get().strip().upper()
                year = int(entry_year.get())
                month = int(entry_month.get())
                day = int(entry_day.get())
                hour = int(entry_hour.get())
                minute = int(entry_min.get())
                scheduled_time = datetime(year, month, day, hour, minute)

                if type_var.get() == "international":
                    flight = InternationalFlight(flight_no, origin, dest, scheduled_time)
                else:
                    flight = DomesticFlight(flight_no, origin, dest, scheduled_time)

                # 可选：检查冲突（简单提示）
                if not self.scheduler.schedule_flight(flight, None):
                    messagebox.showwarning("冲突", "航班时间与现有航班冲突！")
                else:
                    messagebox.showinfo("成功", "航班已添加")
                dialog.destroy()
                self.refresh_list()
            except Exception as e:
                messagebox.showerror("错误", f"输入错误：{e}")

        tk.Button(dialog, text="确定", command=submit).pack(pady=10)

    def sort_by_time(self):
        """按时间排序并刷新列表"""
        sorted_flights = self.scheduler.sort_flights_by_time()
        # 直接重新插入表格
        for row in self.tree.get_children():
            self.tree.delete(row)
        for flight in sorted_flights:
            ftype = "国际" if isinstance(flight, InternationalFlight) else "国内" if isinstance(flight, DomesticFlight) else "普通"
            self.tree.insert("", tk.END, values=(
                flight.flight_no,
                flight.origin,
                flight.destination,
                flight.scheduled_time.strftime("%Y-%m-%d %H:%M"),
                flight.status,
                ftype
            ))

    def detect_conflicts(self):
        """检测冲突并弹窗显示"""
        conflicts = self.scheduler.detect_conflicts()
        if conflicts:
            msg = "检测到以下冲突：\n"
            for c1, c2 in conflicts:
                msg += f"{c1.flight_no} 与 {c2.flight_no} 时间间隔小于30分钟\n"
            messagebox.showwarning("冲突", msg)
        else:
            messagebox.showinfo("无冲突", "没有发现时间冲突。")
    
if __name__ == "__main__":
    root = tk.Tk()
    app = FlightSchedulerApp(root)
    root.mainloop()