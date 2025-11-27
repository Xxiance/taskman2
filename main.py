import os, pygame, random, json, requests
import Task_operator, button
from pygame_design import *
from task_reminder import *

pygame.init()

os.environ['SDL_VIDEO_WINDOW_POS'] = "%d, %d" % (50,50)

screen_x, screen_y = 480, 640
screen_size = screen_x, screen_y
screen = pygame.display.set_mode(screen_size, pygame.NOFRAME)

task_editor = Task_operator.task_operator('tasks.json')

user_editor = Task_operator.user_operator("user_data.json")
user_data = user_editor.open_user_data()


def block_values(task):
        blocks = []
        for index in range(len(task)):
            if blocks == []:
                blocks.append((screen_y//3.1, task[index]))
            else:
                new_block = blocks[0][0] + index * 100
                blocks.append((new_block, task[index]))
        return blocks

def sort_tasks(title_list, get_level = False):
    sorted_list = []

    #sort by level
    for index, title in enumerate(title_list):
        levels = task_editor.get_title_attribute(title_list[index], 'explvl')
        sorted_list.append((levels, title))
    sorted_list = sorted(sorted_list, reverse=True)

    if get_level == True:
        return(sorted_list)
    else:
        new_list = []
        for items in sorted_list:
            new_list.append(items[1])
        return(new_list)

    
def level(x_position, y_position):
        user_data = user_editor.open_user_data()
        level = user_data.get("lvl")
        next_level = user_data.get("nextlvl")
        current_exp = user_data.get("explvl")

        if len(str(level)) == 1:
            level_string = f"0{level}"
        else:
            level_string = str(level)

        if len(str(current_exp)) < 2:
            level_exp = f"0{current_exp}/{next_level}"
        else:
            level_exp = f"{current_exp}/{next_level}"
            
        text_color = COLOR.get("yellow")
        draw_text.text(screen, level_string, x_position+35, y_position+30, 45, text_color)
        draw_text.text(screen,level_exp, x_position+35, y_position+90, 15, COLOR.get("white"))
        return(level)


class edit_user:
    def add_exp(exp_up, task):
        nextlvl = user_data.get("nextlvl")

        user_data["explvl"] += exp_up
        user_data["completed_tasks"].append(task)

        if  user_data["explvl"] >= nextlvl:
            user_data["explvl"] -= nextlvl
            user_data["nextlvl"] = nextlvl + 10 
            user_data["lvl"] += 1

        user_editor.update_user_data(user_data)
        

class window_shapes:
    def top_widget(reward):
        height = screen_y/5
        width = screen_x - 40
        x_position = 20
        y_poisiton = 20
        top_widget = draw_shapes.rounded_square(screen, width, height, x_position, y_poisiton, COLOR.get("violet_light"))
        level(screen_x//4 , y_poisiton)

        reward_screen_button = draw_shapes.circle(screen, COLOR.get("gray"), 50, 90, 80)
        draw_shapes.circle(screen, COLOR.get("yellow"), 25, 100, 70)
        draw_shapes.circle(screen, COLOR.get("white"), 15, 80, 90)

        if reward:
            draw_text.warped_text(screen, reward[0], 220, 50, 15, 12,COLOR.get('white'))

        if button.button(reward_screen_button).hover():
            reward_screen_button_shadow = draw_shapes.circle(screen, COLOR.get("gray_dark"), 50, 90+10, 80+10)
            reward_screen_button = draw_shapes.circle(screen, COLOR.get("yellow"), 50, 90, 80)
            draw_shapes.circle(screen, COLOR.get("gray"), 25, 100, 70)
            draw_shapes.circle(screen, COLOR.get("white"), 15, 80, 90)

        return(reward_screen_button)
        
    
    def bottom_widget(color = COLOR.get("violet_light")):
        height = screen_y/1.45
        width = screen_x - 40
        x_position = 20
        y_position = 168
        bottom_widget = draw_shapes.rounded_square(screen, width, height, x_position, y_position, color)

    def subwidget(text): 
        subwidget_color = COLOR.get("gray")
        subwidget_width = screen_x//2.5 - 10
        subwidget_height = screen_y//8.5*5
        subwidget_x_position = screen_x/12*6.5
        subwidget_y_position = screen_y//3.1
        subwidget = draw_shapes.rounded_square(screen, subwidget_width, subwidget_height, subwidget_x_position, subwidget_y_position, subwidget_color)

        text_color = COLOR.get("white")
        draw_text.warped_text(screen, text, subwidget_x_position+10, subwidget_y_position+20, 15, 13, text_color)


class task_widget:
    def init(task_title, randomize, removed_task = None):

        if removed_task:
            task_title.remove(removed_task)
        
        random_task = random.sample(task_title, 4)  
            
        if randomize:
            value_list = block_values(random_task)
            return value_list
        else:
            new_tasks = sort_tasks(task_title, False)
            y_tasks = []

            button_count = 4
            for item in new_tasks:
                if item in user_data["completed_tasks"]:
                    task_title.remove(item)
                    
            for index in range(button_count):
                y_tasks.append(new_tasks[index])

            value_list = block_values(y_tasks)
            return value_list

    def draw_task_buttons(task_list, quote):

        button_color = COLOR.get("gray")
        button_active_color = COLOR.get("yellow")

        shadow_color = COLOR.get("gray_dark")

        text_color = COLOR.get("white")
        text_active_color = COLOR.get("gray")
        font_size = 13

        height = screen_y//8.5
        width = screen_x//2.5

        x_position = screen_x/12

        window_shapes.subwidget(quote)

        for y_position, items in task_list:
            task_button = draw_shapes.rounded_square(screen, width, height, x_position, y_position, button_color)

            draw_text.text(screen, items, x_position+10, y_position+28, font_size,text_color)
            
            if button.button(task_button).hover():
                task_button_shadow = draw_shapes.rounded_square(screen, width*1.08, height, x_position+10, y_position+15, shadow_color)

                task_button = draw_shapes.rounded_square(screen, width*1.08, height, x_position, y_position, button_active_color)

                draw_text.text(screen, items, x_position+10, y_position+28, font_size+3,text_active_color)

                window_shapes.subwidget(task_editor.get_title_attribute(items, "description"))
                
            if button.button(task_button).onclick():
                return items


def main_menu():
    window_color = COLOR.get("violet_dark")
    screen.fill(window_color)
    window_shapes.bottom_widget()

def sub_window(task):

    task_level = task_editor.get_title_attribute(task, "explvl")
    screen_text = f"complete {task} for {task_level} points?"

    task_lvl = task_editor.get_title_attribute(task, "explvl")

    task_description = task_editor.get_title_attribute(task, "description")

    window_color = COLOR.get("violet_dark")

    screen.fill(window_color)
    window_shapes.bottom_widget()


    complete = draw_text.warped_text(screen, screen_text, 40, 250, 25, 10, COLOR.get("yellow"))
    
    yes_button = draw_shapes.rounded_square(screen, 180, 100, 250, 250, COLOR.get("gray"))
    yes_text = draw_text.text(screen, "YES", 300, 285, 30, COLOR.get("white"))
    if button.button(yes_button).hover():
        yes_button_shadow = draw_shapes.rounded_square(screen, 180, 100, 250+15, 250+15, COLOR.get("gray_dark"))
        yes_button = draw_shapes.rounded_square(screen, 180, 100, 250, 250, COLOR.get("yellow"))
        yes_text = draw_text.text(screen, "YES", 300, 285, 30, COLOR.get("gray"))

    no_button =  draw_shapes.rounded_square(screen, 180, 100, 250, 370, COLOR.get("gray"))
    no_text = draw_text.text(screen, "NO", 310, 400, 30, COLOR.get("white"))
    if button.button(no_button).hover():
        no_button_hover =  draw_shapes.rounded_square(screen, 180, 100, 250+15, 370+15, COLOR.get("gray_dark"))
        no_button =  draw_shapes.rounded_square(screen, 180, 100, 250, 370, COLOR.get("yellow"))
        no_text = draw_text.text(screen, "NO", 310, 400, 30, COLOR.get("gray"))

    if button.button(yes_button).onclick():
        edit_user.add_exp(task_lvl, task)
    return(yes_button, no_button)
    


def main():
    randomize_task = False

    quotes = random.choice(draw_text.quotes)
    window = False
    active_task = []

    tasks = task_editor.get_json_data()
    task_title = list(task_editor.general_attribute("title"))
    
    reward = []
    running = True
    while running:
        main_time().reminder()
        main_time().reset_tasks()
        task_list_4 = task_widget.init(task_title, randomize_task)
        for event in pygame. event.get():
            if event.type == pygame.QUIT:
                running = False

        if window == "sub_window":
            new_window = sub_window(active_task)

            if button.button(new_window[0]).onclick():
                window = "main_menu"
                task_list_4 = task_widget.init(task_title, randomize_task, active_task)
            if button.button(new_window[1]).onclick():
                window = "main_menu"


        else:
            main_menu()
            task_button_title = task_widget.draw_task_buttons(task_list_4, quotes)
            if task_button_title:
                active_task = task_button_title
                window =  "sub_window"
        
        top_widget = window_shapes.top_widget(reward)
        
        if button.button(top_widget).onclick():
            window = "reward_screen"

        exit_button = draw_shapes.circle(screen, COLOR.get("gray_dark"), 40, screen_x - 80, 80)
        draw_text.text(screen, "EXT", screen_x - 104, 67, 20, COLOR.get('yellow'))
        if button.button(exit_button).hover():
            draw_shapes.circle(screen, COLOR.get("black"), 40, screen_x - 70, 90)
            exit_button = draw_shapes.circle(screen, COLOR.get("yellow"), 40+3, screen_x - 80, 80)
            draw_text.text(screen, "EXT", screen_x - 104, 67, 20+3, COLOR.get('gray'))
        if button.button(exit_button).onclick():
            running = False

        pygame.display.flip()
        

    pygame.quit()

if __name__ == "__main__":
    main()