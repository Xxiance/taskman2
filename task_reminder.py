from datetime import *
from win10toast import ToastNotifier as Tnotif
from random import choice
import Task_operator

class main_time:
    def __init__(self):
        self.current_time = datetime.now()
        self.current_hour = int(self.current_time.strftime("%H"))
        self.current_minute = int(self.current_time.strftime("%M"))
        self.current_second = int(self.current_time.strftime("%S"))
    def reminder(self):
        quotes = ["monkey see, monkey do, MONKEY GOT THINGS TO DO",
                  "wakey wakey, your to do list is hell",
                  "bub how is it that hard to work?",
                  "DING DING DING DING, I'm doing my job DO YOURS",
                  "work yourself NOW!",
                  "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA",
                  "Work -> reward -> work -> reward so DO YOUR WORK"
                  ]


        time_reminder = [7, 10, 12,13, 16]
        times_per_min = [10, 30, 50]

        print(self.current_hour, self.current_minute, self.current_second)
        if self.current_hour in time_reminder and self.current_minute == 0:
            if self.current_second in times_per_min:
                Tnotif().show_toast("PRODUCTIVITY", choice(quotes), duration = 10,)

    def reset_tasks(self):
        user_editor = Task_operator.user_operator("user_data.json")
        user_data = user_editor.open_user_data()
        if self.current_hour == 10 and self.current_minute == 47 and self.current_second == 0:
            user_data['completed_tasks'] = []
            user_editor.update_user_data(user_data)
