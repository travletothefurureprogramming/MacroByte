import board
from kmk.kmk_keyboard import KMKKeyboard
from kmk.keys import KC
from kmk.scanners.keypad import KeysScanner

keyboard = KMKKeyboard()

PINS = [board.D9, board.D10, board.D11]

keyboard.matrix = KeysScanner(
    pins=PINS,
    value_when_pressed=False,
)

keyboard.keymap = [
    [
        KC.LCTRL(KC.C),                  
        KC.send_text('git push\n'),     
        KC.LCTRL(KC.SLASH)             
    ]
]

if __name__ == '__main__':
    keyboard.go()