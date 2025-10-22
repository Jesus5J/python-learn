# 监听键盘按键demo
from pynput.keyboard import Key,Listener,KeyCode

def on_press(key):
    if key == KeyCode.from_char('w'):
        print("你按下了w键")
    elif key == KeyCode.from_char('s'):
        print("你按下了s键")
    elif key == KeyCode.from_char('a'):
        print("你按下了a键")
    elif key == KeyCode.from_char('d'):
        print("你按下了d键")
    
    print()

with Listener(on_press=on_press) as listener:
    listener.join()
