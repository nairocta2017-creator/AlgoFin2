from kivy.app import App
from kivy.uix.label import Label

class AlgoFinApp(App):
    def build(self):
        return Label(text='Olá, AlgoFin!')

if __name__ == '__main__':
    AlgoFinApp().run()
