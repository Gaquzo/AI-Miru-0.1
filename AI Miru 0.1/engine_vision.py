import pyautogui
import base64
import requests

class VisionAnalyzer:
    def __init__(self, api_key):
        self.api_key = api_key

    def capture_screen(self):
        # Делаем скриншот и сохраняем его временно
        path = "temp_chart.jpg"
        pyautogui.screenshot(path)
        return path

    def get_oracle_advice(self, img_path):
        # Кодируем изображение для передачи в ИИ
        with open(img_path, "rb") as f:
            b64_img = base64.b64encode(f.read()).decode('utf-8')

        prompt = "Ты — Рыночный Оракул. Проанализируй график BTC/USDT. Найди манипуляции и дай вердикт: ACTION (BUY/SELL/WAIT), SL, TP."

        payload = {
            "model": "gpt-4o",
            "messages": [{"role": "user", "content": [
                {"type": "text", "text": prompt},
                {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{b64_img}"}}
            ]}]
        }
        
        response = requests.post("https://api.openai.com/v1/chat/completions",
                                 headers={"Authorization": f"Bearer {self.api_key}"}, json=payload)
        return response.json()['choices'][0]['message']['content']
    def get_oracle_advice(self, img_path, mode="Passive"):
        # 1. Добавляем логику выбора режима
        risk_text = "Будь крайне консервативен." if mode == "Passive" else "Ищи агрессивные точки входа, работай на опережение."
        
        with open(img_path, "rb") as f:
            b64_img = base64.b64encode(f.read()).decode('utf-8')

        # 2. Обновляем промпт, включая в него инструкции по режиму
        prompt = f"""
        Ты — Рыночный Оракул. Режим торговли: {mode}. 
        Инструкция: {risk_text} 
        Проанализируй этот график BTC/USDT. Найди манипуляции и дай вердикт: ACTION (BUY/SELL/WAIT), SL, TP.
        """

        payload = {
            "model": "gpt-4o",
            "messages": [{"role": "user", "content": [
                {"type": "text", "text": prompt},
                {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{b64_img}"}}
            ]}]
        }
        
        response = requests.post("https://api.openai.com/v1/chat/completions",
                                 headers={"Authorization": f"Bearer {self.api_key}"}, json=payload)
        return response.json()['choices'][0]['message']['content']