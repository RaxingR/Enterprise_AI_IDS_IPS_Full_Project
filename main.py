
from realtime_ids import start_ids
from dashboard import start_dashboard
import threading

if __name__ == "__main__":
    t1 = threading.Thread(target=start_ids)
    t2 = threading.Thread(target=start_dashboard)
    t1.start()
    t2.start()
