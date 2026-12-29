# MicroPython no Pico: primeiros passos
# Dostoiewsky Carvalho | DostoLab Tecnologia LTDA | https://dostolab.com.br
# Licença: veja o arquivo LICENSE

from machine import Pin
import utime

led_onboard = Pin(25, Pin.OUT)    # led_da_placa pino 25, saída
button = Pin(15, Pin.IN, Pin.PULL_DOWN)    # botão pino 15, entrada, resistor interno pull down
led_onboard.value(1)    # liga o led da placa

while True:
    if button.value():    # se o botão for pressionado, value() == 1
        for pisca in range(7):  # led vai piscar 7x
            led_onboard.toggle()    # toggle = inverte
            utime.sleep(0.15)
