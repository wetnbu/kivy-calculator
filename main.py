# для запуска
from kivy.app import App
#для вида
from kivy.uix.button import Button
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout
# для логики наведения
from kivy.properties import BooleanProperty, ListProperty


# неизменяемость и размер окна
from kivy.config import Config
#для корня
from math import sqrt
LIST_OPERATIONS = ['%', 'CE', 'C', 'DEL', '1/x', 'x²', '√√', '/', 'X', '-', '+', '=', '+/-']
STANDART_SIZE_SCREEN = (500, 320)
#Config.set('graphics', 'resizable', 0) # для неизменяемости окна

def save_pos():
    with open('pos', '+w') as f:
        f.write(str(Window.height) + '\n' + str(Window.width))

def read_pos():
  try:
    with open('pos', '+r') as f:
        pos = f.readlines()
        if not pos:
            return STANDART_SIZE_SCREEN
        l = []
        for i in pos:
            l.append(int(i))
        return tuple(l)  
  except FileNotFoundError:
      with open('pos', 'x'):
          pass
      return STANDART_SIZE_SCREEN
       
height, width = read_pos()
Config.set('graphics', 'height', height)
Config.set('graphics', 'width', width)
#иконка
Config.set('kivy', 'window_icon', 'icon.png')

del Config

from kivy.core.window import Window  
class CalculatorApp(App): 
    def update_label(self, instance):
        """Логика приложения"""
        n = False
        a = False
        try:
            self.lb.text = str("{:,}".format(int(str(self.lb.text).replace(" ", ""))))
        except Exception:
            pass
        self.lb.text = self.lb.text.replace(",", " ")
        for i in range(1, 10):
            if str(i) == instance.text:
                n = True
        if  n:    
            self.lb_func.text = str(eval(str(self.lb.text).replace(" ", "")))
        else:
            for i in LIST_OPERATIONS:
                if i == instance.text:
                    a = True
            if a:
                self.lb_func.text += instance.text  
            if instance.text == '=':
                self.lb_func.text = ''    
            else:
                self.lb_func.text = self.lb.text    
           
               

    def clear(self, instance):
        self.lb.text = "0"
        self.lb_func.text = ''
        self.update_label(instance)


    def add_number(self, instance):
        if self.lb.text == "Error":
            self.lb.text = "0"
        if self.lb.text == "0":
            self.lb.text = ""
        self.lb.text = self.lb.text + instance.text
        self.update_label(instance)    


    def add_operation(self, instance):   
        if self.lb.text == "Error":
            self.lb.text = "0"
        if instance.text == "X":
            f = "*"
            self.lb.text = self.lb.text + f
            self.update_label(instance)    
        elif instance.text == ",":
            f = "."
            self.lb.text = self.lb.text + f
            self.update_label(instance)    
        else:
            self.lb.text = self.lb.text + instance.text        
            self.update_label(instance)    

    

    def rezult(self, instance):
        try:
            self.lb.text = str(eval(str(self.lb.text).replace(" ", "")))
        except Exception:
            self.lb.text = "Error"
        self.update_label(instance)

    def spec(self, instance):
        if instance.text == "1/x":
            try:
                str(eval(str(self.lb.text).replace(" ", "")))
                self.lb.text = str(eval("1 / " + str(self.lb.text).replace(" ", "")))
            except Exception:
                self.lb.text = "Error"
            self.update_label(instance)

        elif instance.text == "x²":
            try:
                self.lb.text = str(eval(str(self.lb.text + '**2').replace(" ", "")))
                self.update_label(instance)
            except Exception:
                self.lb.text = "Error"
        elif instance.text == "+/-":
            try: 
                if int(str(self.lb.text).replace(" ", "")) > 0:
                    self.lb.text = "-" + self.lb.text
                    self.update_label(instance)
                elif int(str(self.lb.text.replace(" ", ""))) < 0:  
                    self.lb.text = str(abs(int(str(self.lb.text).replace(" ", "")))) 
                    self.update_label(instance)
            except Exception:
                self.lb.text = "Error"        
        elif instance.text == "√":
            try:
                self.lb.text = str(self.lb.text).replace(" ", "")
                self.lb.text = str(round(sqrt(float(eval(str(self.lb.text)))), 9))
            except Exception:
                self.lb.text = "Error"
            self.update_label(instance)
        elif instance.text == "DEL":
            if self.lb.text == 'Error':
                self.lb.text = ''
            self.lb.text = self.lb.text[0:(int(len(self.lb.text)) - 1)]
            self.update_label(instance)
            if self.lb.text == "":
                self.lb.text = "0"
        self.update_label(instance)        
    

    def _update_label_text_size(self, instance, size):
        instance.text_size = (instance.width - 10, instance.height + 20)
        instance.shorten = True

    def update_func(self, instance, size):
        instance.text_size = (Window.width - 10, Window.width)
        instance.shorten = True

    def topmost(self, instance):
        import win32con, win32gui
        
        wind = win32gui.FindWindow(None, 'Калькулятор')
        if not self.status_topmost:
            win32gui.SetWindowPos(
            wind,
            win32con.HWND_TOPMOST,
            0,0,
            0,0,
            win32con.SWP_NOSIZE | win32con.SWP_NOMOVE
        )
            self.status_topmost = True
           


        elif self.status_topmost:
            win32gui.SetWindowPos(
            wind,
            win32con.HWND_NOTOPMOST,
            0,0,
            0,0,
            win32con.SWP_NOSIZE | win32con.SWP_NOMOVE
            )
            self.status_topmost = False
      

        del win32con, win32gui

    def build(self):
        """Основное приложение и его вид"""  
        self.icon = 'images\icon.png'
        self.status_topmost = False

        Window.minimum_width = 240
        Window.minimum_height = 400
   #     Window.borderless = True
        a = .08
        Window.clearcolor = (a, a , a , 1)  #светло-серый

        

        self.bl = BoxLayout(orientation = 'vertical')
        # эта кнопка для  настроек
        import platform
        if platform.platform() == platform.win32_edition or platform.win32_is_iot or platform.win32_ver:
            self.home_btn = HoverButton(size_hint = (None, None), width=50,height=50 ,background_color= [1, 1, 1, 1], on_press = self.topmost, background_normal='images\ormalhome.png', background_down='images\ormalhome.png',)
            self.bl.add_widget(self.home_btn)

        self.gr = GridLayout(padding = 5, spacing = 3, size_hint = [1, 1], cols = 4)
        self.lb = Label(text="0", font_size=50, halign="right", valign="bottom", size_hint = [1, .40], bold = True)
        self.lb.bind(size=self._update_label_text_size)

        self.lb_func = Label(text ='', font_size = 20, halign="right", valign="center", size_hint = [1, .2])
        self.lb_func.bind(size= self.update_func)
        self.bl.add_widget(self.lb)
        self.bl.add_widget(self.lb_func)

        # переборка цветов и создание кнопок

        self.gr.add_widget(HoverButton(text="%", on_press = self.add_operation, background_color = [.4, .4, .4, .3]))
        self.gr.add_widget(HoverButton(text="CE",  on_press = self.clear, background_color = [.4, .4, .4, .3]))
        self.gr.add_widget(HoverButton(text="C", on_press = self.clear, background_color = [.4, .4, .4, .3]))
        self.gr.add_widget(HoverButton(text = 'DEL',on_press = self.spec, background_color =[.4, .4, .4, .3]))

        self.gr.add_widget(HoverButton(text="1/x", on_press = self.spec, background_color = [.4, .4, .4, .3]))
        self.gr.add_widget(HoverButton(text="x²" , on_press = self.spec, background_color = [.4, .4, .4, .3]))
        self.gr.add_widget(HoverButton(text="√", on_press = self.spec, bold = True, background_color = [.4, .4, .4, .3]))
        self.gr.add_widget(HoverButton(text="/", on_press = self.add_operation, bold = True, background_color = [.4, .4, .4, .3]))

        self.gr.add_widget(HoverButton(text="7", on_press = self.add_number, background_color = [.6, .6, .6, .3]))
        self.gr.add_widget(HoverButton(text="8", on_press = self.add_number, background_color = [.6, .6, .6, .3]))
        self.gr.add_widget(HoverButton(text="9", on_press = self.add_number, background_color = [.6, .6, .6, .3]))
        self.gr.add_widget(HoverButton(text="X", on_press = self.add_operation, background_color = [.4, .4, .4, .3]))

        self.gr.add_widget(HoverButton(text="4", on_press = self.add_number, background_color = [.6, .6, .6, .3]))
        self.gr.add_widget(HoverButton(text="5", on_press = self.add_number, background_color = [.6, .6, .6, .3]))
        self.gr.add_widget(HoverButton(text="6", on_press = self.add_number, background_color = [.6, .6, .6, .3]))
        self.gr.add_widget(HoverButton(text="-", on_press = self.add_operation, bold = True, background_color =[.4, .4, .4, .3] ))

        self.gr.add_widget(HoverButton(text="1", on_press = self.add_number, background_color =[.6, .6, .6, .3] ))
        self.gr.add_widget(HoverButton(text="2", on_press = self.add_number, background_color =[.6, .6, .6, .3] ))
        self.gr.add_widget(HoverButton(text="3", on_press = self.add_number, background_color =[.6, .6, .6, .3] ))
        self.gr.add_widget(HoverButton(text="+", on_press = self.add_operation, background_color = [.4, .4, .4, .3]))

        self.gr.add_widget(HoverButton(text="+/-", on_press = self.spec, background_color = [.6, .6, .6, .3]))
        self.gr.add_widget(HoverButton(text="0", on_press = self.add_number, background_color = [.6, .6, .6, .3]))
        self.gr.add_widget(HoverButton(text=",", on_press = self.add_operation, bold = True, background_color = [.6, .6, .6, .3]))
        self.gr.add_widget(HoverButton(text="=", on_press = self.rezult, background_color = [.8, .8, .8, .6],))

        self.bl.add_widget(self.gr)


        
        return self.bl
    

 

class HoverBehever:
   
    hovered = BooleanProperty(False)
   
    """Нужен для подсветки без кпонки"""

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        from kivy.core.window import Window
        # привязал позицию мыши к мыши
        Window.bind(mouse_pos = self._on_mouse_pos)
    


    def _on_mouse_pos(self, window, pos):
        if not self.get_root_window():
            return
        inside = self.collide_point(*self.to_widget(*pos))
        if self.hovered == inside:
            return
        # переводим глобальную позицию мыши в локальные координаты виджета
        self.hovered = inside
        if inside:
            try:
                self.on_enter()
            except Exception:
                pass
        else:
            try:
                self.on_leave()
            except Exception:
                pass
    def on_enter(self):
        """Когда наведен"""
        pass    

    def on_leave(self):
        """Когда не наведен"""
        pass


class HoverButton(HoverBehever, Button):
    """Простая кнопка  с подстведкой при наведении"""
    hover_color = ListProperty([.78, .78, .78, .3])
    normal_color = ListProperty([0, 0, 0, 1])
    def __init__(self,**kwargs):
        kwargs.setdefault("background_normal", "")
        kwargs.setdefault("background_down", "")
        super().__init__(**kwargs)
        self.normal_color = self.background_color

        self.bind(state = self.on_state_change)

    def on_state_change(self, instance, value):
        # Эффект нажатия (затемнение)
        if value == 'down':
            self.background_color = [.1, .2, .1, .2]
        else:
            self.background_color = self.normal_color
            



    def on_enter(self):
        """Логика подсветки"""
        self.background_color = self.normal_color
        if self.normal_color ==[.4, .4, .4, .3]:
            self.hover_color = [.6, .6, .6, .3]
            self.background_color = self.hover_color
        if self.normal_color == [.6, .6, .6, .3]:
            self.hover_color =  [.4, .4, .4, .3]
            self.background_color = self.hover_color
        if self.normal_color == [.8, .8, .8, .6]:
            self.hover_color = [.7, .7, .7, .5]
            self.background_color = self.hover_color
        if self.normal_color == [1, 1, 1, 1]:
            self.hover_color = [1, 1, 1, .5]
            self.background_color = self.hover_color

           
             

    def on_leave(self):
        self.background_color = self.normal_color
                  

CalculatorApp.title = "Калькулятор"

if __name__ == "__main__":    
    CalculatorApp().run()
    save_pos()