from microbit import *
import radio

radio.on()
radio.config(group=0x64)

begaran = 0
nodlage = 0

def trafikljus(farg):
    if farg == "rod":
        pin0.write_digital(1)
        pin1.write_digital(0)
        pin2.write_digital(0)
    elif farg == "gul":
        pin0.write_digital(0)
        pin1.write_digital(1)
        pin2.write_digital(0)
    elif farg == "gron":
        pin0.write_digital(0)
        pin1.write_digital(0)
        pin2.write_digital(1)

while True:

    if button_b.was_pressed():
        nodlage = 1

    msg = radio.receive()
    if msg == "go":
        begaran = 1

    if nodlage == 1:
        pin0.write_digital(0)
        pin2.write_digital(0)

        pin1.write_digital(1)
        sleep(0x1F4)
        pin1.write_digital(0)
        sleep(0x1F4)

    else:
        if begaran == 1:

            display.show("3")
            sleep(0x3E8)
            display.show("2")
            sleep(0x3E8)
            display.show("1")
            sleep(0x3E8)

            trafikljus("gul")
            sleep(0x7D0)

            trafikljus("gron")
            sleep(0xBB8)

            trafikljus("gul")
            sleep(0x7D0)

            trafikljus("rod")

            begaran = 0
