from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.core.window import Window
from kivy.clock import Clock
import requests
import threading

Window.clearcolor = (0.05, 0.05, 0.1, 1)

class WeatherApp(App):
    def build(self):
        self.title = "Погода"
        layout = BoxLayout(orientation='vertical', padding=30, spacing=20)
        
        self.title_label = Label(text="Погода", font_size='30sp', bold=True, size_hint_y=None, height=60, color=(0.8, 0.9, 1, 1))
        layout.add_widget(self.title_label)

        self.input_field = TextInput(hint_text='Введи город...', size_hint_y=None, height=60, background_color=(0.2, 0.2, 0.25, 1), foreground_color=(1, 1, 1, 1), font_size='20sp', padding=[15, 15])
        layout.add_widget(self.input_field)
        
        self.search_btn = Button(text='УЗНАТЬ ПОГОДУ', size_hint_y=None, height=60, background_color=(0.1, 0.5, 0.8, 1), font_size='18sp', bold=True)
        self.search_btn.bind(on_press=self.start_search)
        layout.add_widget(self.search_btn)
        
        layout.add_widget(Label(size_hint_y=None, height=20))
        
        self.result_label = Label(text="Введи город и нажми кнопку", font_size='24sp', halign='center', valign='middle', color=(0.9, 0.9, 0.9, 1))
        self.result_label.bind(size=self.result_label.setter('text_size'))
        layout.add_widget(self.result_label)
        return layout

    def start_search(self, instance):
        city = self.input_field.text.strip()
        if city:
            self.result_label.text = f"Ищу {city}..."
            self.search_btn.disabled = True
            threading.Thread(target=self.get_weather, args=(city,)).start()

    def get_weather(self, city):
        try:
            geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1&language=ru&format=json"
            geo_res = requests.get(geo_url, timeout=10).json()
            if 'results' not in geo_res:
                Clock.schedule_once(lambda dt: self.update_ui("❌ Город не найден.", False))
                return
            lat = geo_res['results'][0]['latitude']
            lon = geo_res['results'][0]['longitude']
            city_name = geo_res['results'][0]['name']
            weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
            weather_res = requests.get(weather_url, timeout=10).json()
            weather = weather_res['current_weather']
            result_text = f"{city_name}\n\n🌡 {weather['temperature']}°C\n\n💨 Ветер: {weather['windspeed']} км/ч"
            Clock.schedule_once(lambda dt: self.update_ui(result_text, True))
        except Exception:
            Clock.schedule_once(lambda dt: self.update_ui("⚠️ Ошибка сети.\nПроверь интернет.", False))

    def update_ui(self, text, success):
        self.result_label.text = text
        self.search_btn.disabled = False

if __name__ == '__main__':
    WeatherApp().run()
