import json

class task_operator:
    def __init__(self, json_file):
        self.json_file = json_file
    
    def get_json_data(self):
        with open(self.json_file) as main_file:
            json_data = json.load(main_file)
            return(json_data)

    def update_json(self, new_data):
        with open(self.json_file, 'w') as main_file:
            main_file.write(json.dumps(new_data,indent=2))

    def add_task(self, new_task):
        json_data = (self.get_json_data()).copy()
        new_task.update({"id":len(json_data)+1})
        title_list = []
        for titles in json_data:
            title_list.append(titles["title"])

        if new_task["title"] in title_list:
            return("Task already exists")
        else:
            json_data.append(new_task)
            self.update_json(json_data)
            return(f"{new_task} was added")

    def toggle_task(self, task_title):
        json_data = self.get_json_data()
        task_exist = False

        for item_index, item in enumerate(json_data):
            if task_title == item['title']:
                task_index = item_index
                task_exist = True
                break
            else: 
                task_exist = False

        while task_exist:
            task_status = json_data[task_index].get('status')
            if task_status == 'passive':
                json_data[task_index]['status'] = 'active'
                self.update_json(json_data)
                break
            elif task_status == 'active':
                json_data[task_index]['status'] = 'passive'
                self.update_json(json_data)
                break

    def remove_task(self, task_title):
        json_data = self.get_json_data()
        title_list = []
        for data_count in range(len(json_data)):
            for items, attributes in json_data[data_count].items():
                if items == "title": 
                    title_list.append(attributes)

                if task_title in title_list:
                    del json_data[data_count]
                    self.update_json(json_data)
                    return(f"{json.dumps(json_data,indent=2)}")
                
    def get_title_attribute(self, task_title, task_item):
        json_data = self.get_json_data()

        for title_id, title in enumerate(json_data):
            if title['title'] == task_title:
                return title[task_item]

    def general_attribute(self, input_attribute, title = False):
        json_data = self.get_json_data()
        item_set = set()
        item_dict = {}
        for item_index, item_id in enumerate(json_data):
            task = json_data[item_index]
            if title == False:
                item_set.add(task[input_attribute])
            else:
                item_dict.update({task.get('title'):task[input_attribute]})
        if title == False:
            return(item_set)
        else:
            return(item_dict)
    
    def lay_title(self, input_title):
        json_data = self.get_json_data()
        titles = self.general_attribute('title')
        #print(titles)
        if input_title in titles:
            for task_index, task in enumerate(json_data):
                if task.get('title') == input_title:
                    return(json.dumps(task,indent=2))
                        
    def edit_task(self, title, task, new_value):
        json_data = self.get_json_data()

        for item_index, items in enumerate(json_data):
            if items['title'] == title:
                items[task] = new_value
                self.update_json(json_data)
                return(json.dumps(json_data[item_index], indent=2))





task = {
    "title": "Read",
    "description": "milk, eggs, and bread",
    "date": "20/06/26",
    "time": 60,
    "reapeat": False,
    "tags": ["morning", "errands"],
    "status": "active"
  }



class user_operator:
    def __init__(self, user_file):
        self.user = user_file
    
    def open_user_data(self):
        with open(self.user) as user_file:
            user_data = json.load(user_file)
            return user_data
    
    def update_user_data(self, new_data):
        with open(self.user, 'w') as new_file:
            new_file.write(json.dumps(new_data, indent=2))

'''
class schedule_operator:
    def __init__(self, schedule_file):
        self.schedule_file = schedule_file
    
    def open_schedule_data(self):
        with open(self.schedule_file) as sched_file:
            data = json.load(sched_file)
            return data
        
    def get_title_attributes(self, input_title, attribute = 0):
        schedule = self.open_schedule_data()
        for index, item in enumerate(schedule):
            if item['title'] == input_title:
                print(schedule[index])
'''