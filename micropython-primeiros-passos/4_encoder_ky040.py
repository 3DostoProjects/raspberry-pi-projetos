# MicroPython no Pico: primeiros passos
# Dostoiewsky Carvalho | DostoLab Tecnologia LTDA | https://dostolab.com.br
# Licença: veja o arquivo LICENSE

#  ENCODER ROTATIVO (KY-040) E INTERRUPÇÃO (IRQ)
#  Explicação top sobre o Código e sobre o Encoder: https://www.youtube.com/watch?v=SUDu8LW7598

from machine import Pin
from time import sleep

dt = 20
clk = 21
sw = 18

dtPin = Pin(dt, Pin.IN)        # a placa do encoder tem resistor 10k (senão Pin.PULL_UP)
clkPin = Pin(clk, Pin.IN)      # a placa do encoder tem resistor 10k
swPin = Pin(sw, Pin.IN)      # a placa do encoder tem resistor 10k

ultimo_estado = (dtPin.value() << 1) | clkPin.value()    # desloca um bit para esquerda e adiciona bit clkPin

# Função Girar o Encoder
def rotaryChange(pin):
    global ultimo_estado
    novo_estado = (dtPin.value() << 1) | clkPin.value()
    if novo_estado == ultimo_estado:
        return    # não faz nada
    transicao = (ultimo_estado << 2) | novo_estado
    if (transicao == 0b1110) or (transicao == 0b0001):
        print('sentido horário')
    elif transicao == 0b1101 or transicao == 0b0010:
        print('sentido anti-horário')
    ultimo_estado = novo_estado
    print('clk: ', clkPin.value(), 'dt: ', dtPin.value())

# Função Apertar Chave SW
ultimo_sw = swPin.value()
def swChange(pin):
    global ultimo_sw
    novo_sw = swPin.value()
    if novo_sw == ultimo_sw:
        return
    ultimo_sw = novo_sw
    print('botao: ', swPin.value())
  
# Manipuladores (handlers) de Interrupção
dtPin.irq (handler = rotaryChange, trigger = Pin.IRQ_FALLING | Pin.IRQ_RISING)
clkPin.irq (handler = rotaryChange, trigger = Pin.IRQ_FALLING | Pin.IRQ_RISING)
swPin.irq (handler = swChange, trigger = Pin.IRQ_FALLING | Pin.IRQ_RISING)
print(dtPin.value(), clkPin.value(), swPin.value())    # exibe uma vez no ínício

while True:
    sleep(1)
