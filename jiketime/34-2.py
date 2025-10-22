from pynput.keyboard import Key,Listener,KeyCode
background = [[0,0,0],
              [0,"x",0],
              [0,0,0]]

for i in range(len(background)):
    print(background[i])

def on_press(key):
    if key == KeyCode.from_char('w'):
        print("你按下了w键")
        if background[1][1] == "x":
            background[1][1] = 0
            background[0][1] = "x"