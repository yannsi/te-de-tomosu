# main.py — 手でともす（Pico W 側）
#
# パソコンやスマホのページから、USBの線を通して1行ずつ命令が届きます。
#   L1     … 基板のLEDをつける
#   L0     … 基板のLEDを消す
#   A90    … サーボを90度にする（0〜180。GP15 につないだとき）
#   ?      … 生きているか確かめる（「OK」と返す）
#
# Thonny などで、このファイルを Pico W に「main.py」という名前で保存してください。
# 電源を入れるたびに自動で動きます。

import sys
import select
from machine import Pin, PWM

led = Pin("LED", Pin.OUT)        # Pico W の基板のLED（無線チップ側にある）

# サーボ（つないでいなくても問題ありません）
servo = PWM(Pin(15))
servo.freq(50)

def set_angle(deg):
    deg = max(0, min(180, deg))
    # 0度=0.5ミリ秒、180度=2.5ミリ秒のパルス（よくあるSG90の場合）
    us = 500 + deg * 2000 // 180
    servo.duty_ns(us * 1000)

def reply(text):
    sys.stdout.write(text + "\n")

poll = select.poll()
poll.register(sys.stdin, select.POLLIN)

# 起動の合図に、LEDを3回点滅
import time
for _ in range(3):
    led.on(); time.sleep(0.1); led.off(); time.sleep(0.1)
reply("READY")

while True:
    if not poll.poll(1000):      # 1秒待っても何も来なければ、もう一度待つ
        continue
    line = sys.stdin.readline().strip()
    if not line:
        continue
    try:
        if line == "L1":
            led.on(); reply("LED ON")
        elif line == "L0":
            led.off(); reply("LED OFF")
        elif line[0] == "A":
            deg = int(line[1:])
            set_angle(deg); reply("ANGLE " + str(deg))
        elif line == "?":
            reply("OK")
        else:
            reply("?? " + line)
    except Exception as e:
        reply("ERR " + str(e))
