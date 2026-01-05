import os

# Проверяем, видит ли скрипт своих соседей физически
files = os.listdir('.')
print(f"Файлы в папке: {files}")

if 'engine_vision.py' in files:
    print("✅ СИСТЕМА ВИДИТ МОДУЛЬ VISION")
else:
    print("❌ ФАЙЛ VISION НЕ НАЙДЕН В КОРНЕ")
import sys
import os

# Принудительно добавляем папку проекта в систему поиска Python
current_dir = os.path.dirname(os.path.abspath(__file__))
if current_dir not in sys.path:
    sys.path.append(current_dir)

# Теперь твои импорты точно сработают
from engine_vision import VisionAnalyzer
from engine_trade import BinanceBroker
from engine_risk_pro import AdaptiveRisk
import time
import os
# Импортируем твои созданные модули
from engine_vision import VisionAnalyzer
from engine_trade import BinanceBroker
from engine_risk_pro import AdaptiveRisk

# --- НАСТРОЙКИ БОТА ---
# Вставь свои ключи здесь или используй .env файл
OPENAI_KEY = "ТВОЙ_КЛЮЧ_OPENAI"
BINANCE_API = "ТВОЙ_КЛЮЧ_BINANCE"
BINANCE_SECRET = "ТВОЙ_СЕКРЕТ_BINANCE"

def start_miru():
    print("==========================================")
    print("   AI MIRU 0.1: СИСТЕМА ИНИЦИАЛИЗИРОВАНА  ")
    print("==========================================")
    
    # Инициализация всех систем
    try:
        vision = VisionAnalyzer(OPENAI_KEY)
        broker = BinanceBroker(BINANCE_API, BINANCE_SECRET)
        risk_manager = AdaptiveRisk(base_risk=1.0) # Риск 1% от депо
        
        print("Статус: Все модули загружены успешно.")
    except Exception as e:
        print(f"Ошибка при запуске модулей: {e}")
        return

    # Главный рабочий цикл
    while True:
        print("\n[МОНИТОРИНГ] Захват экрана и анализ...")
        
        try:
            # 1. Делаем скриншот
            shot_path = vision.capture_screen()
            
            # 2. Оракул анализирует картинку
            # (Раскомментируй строку ниже, когда добавишь реальный ключ OpenAI)
            # advice = vision.get_oracle_advice(shot_path)
            # print(f"[ОРАКУЛ]: {advice}")
            
            print("Анализ завершен. Ожидание следующего такта (20 сек)...")
            time.sleep(20)
            
        except KeyboardInterrupt:
            print("\nСистема остановлена пользователем.")
            break
        except Exception as e:
            print(f"Критическая ошибка в цикле: {e}")
            time.sleep(10)

if __name__ == "__main__":
    start_miru()
