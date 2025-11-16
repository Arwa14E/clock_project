import time
from clock.logic import get_current_time

def show_time():
    try:
        while True:
            current_time = get_current_time()
            print(f"الوقت الحالي: {current_time}", end="\r")
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nتم إيقاف الساعة")