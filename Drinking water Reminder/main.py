import time
from plyer import notification 
while True:
    print("Drink water")
    notification.notify(title="Please Drink Water",message="Drink water",)
    time.sleep(60*60)
