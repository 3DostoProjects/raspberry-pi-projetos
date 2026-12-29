# MicroPython no Pico: primeiros passos
# Dostoiewsky Carvalho | DostoLab Tecnologia LTDA | https://dostolab.com.br
# Licença: veja o arquivo LICENSE

# BLINK EM MICROPYTHON
import machine 
from time import sleep

# Configurando o pino 25 da placa como saída
led_onboard = machine.Pin(25, machine.Pin.OUT)

while True:
    led_onboard.high()
    sleep(0.3)
    led_onboard.low()
    sleep(0.2)
