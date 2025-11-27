import button
import textwrap
import Task_operator
from pygame_design import *

class button_blocks:
    def __init__(self,surface,task,window_size):
        self.surface = surface
        self.task_length = len(task)
        self.task = task
 
        self.x_window, self.y_window = window_size
        self.blocks = []
        for index in range(self.task_length):
            if self.blocks == []:
                self.blocks.append((self.y_window//3.1, self.task[index]))
            else:
                new_block = self.blocks[0][0] + (index) * 100
                self.blocks.append((new_block, self.task[index]))


    def task_block(self):
        block_color = COLOR.get("gray_dark")
        block_color_hover = COLOR.get("yellow")

        text_color = COLOR.get("white")
        text_color_hover = COLOR.get("gray_dark")

        self.x_position = self.x_window//12

        self.width = self.x_window/2.5
        self.height = self.y_window//8.5

        for y_position, text in self.blocks:
            self.block_shape = draw_shapes.rounded_square(self.surface, self.width, self.height, self.x_position, y_position, block_color)
            self.block_text = draw_text.text(self.surface, text, self.x_position+10, y_position+30, 15, text_color)
            
    def sub_widget(self):
        subwidget_color = COLOR.get("gray_dark")
        subwidget_color_hover = COLOR.get("yellow")
        subwidget_width = self.width
        subwidget_height = self.height*5
        subwidget_x = self.x_position*6
        subwidget_y = self.y_window//3.1
        subwidget = draw_shapes.rounded_square(self.surface,subwidget_width, subwidget_height,subwidget_x, subwidget_y, subwidget_color)


                


class widgets:
    def __init__(self, surface, screen_size):
        self.surface = surface
        self.x_window,self.y_window = screen_size
        self.widget_color = COLOR.get("violet_light")
        self.width = self.x_window-40
        self.x_window = (self.x_window/20)-5

    def top_widget(self):
        height = self.y_window/5
        y_window = (self.y_window/30)
        draw_shapes.rounded_square(self.surface, self.width, height, self.x_window, y_window,self.widget_color)

    def task_widget(self):
        height = (self.y_window/1.5) + 20
        y_window = (self.y_window/4) + 10
        draw_shapes.rounded_square(self.surface,self.width, height, self.x_window, y_window, self.widget_color)
