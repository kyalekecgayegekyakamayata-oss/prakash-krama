from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.core.window import Window

Window.clearcolor = (0, 0, 0, 1)

class SarathiApp(App):
    def build(self):
        layout = BoxLayout()
        label = Label(text='SARATHI SYSTEM ACTIVE', font_size='32sp', color=(1, 1, 1, 1))
        layout.add_widget(label)
        return layout

if __name__ == '__main__':
    SarathiApp().run()