# MicroPython no Pico: primeiros passos
# Dostoiewsky Carvalho | DostoLab Tecnologia LTDA | https://dostolab.com.br
# Licença: veja o arquivo LICENSE

from machine import Pin, I2C
from ssd1306 import SSD1306_I2C
from time import sleep

# Escolha dos pinos do I2C
i2c = I2C(0, sda=Pin(16) ,scl=Pin(17) ,freq=100000)

# Criar e instanciar um objeto oled
oled = SSD1306_I2C(128, 64, i2c)

# Criar e intanciar objetos led e botão
led_onboard = Pin(25, Pin.OUT)

# O pino do botão foi setado com um resistor de pull_down
button = Pin(15, Pin.IN, Pin.PULL_DOWN)

# O pino do botão_2 foi setado com um resistor de pull_down
button_2 = Pin(20, Pin.IN, Pin.PULL_DOWN)

# Inicialização do Display
oled.init_display()
oled.fill(0)    # preenchimento com 0 ou 1
oled.text(" 3DostoProjects", 2, 4)    # texto e posição(x,y)
oled.rect(0, 0, 128, 15, 1)
oled.rect(0, 16, 16, 16, 1)
oled.text("0", 20, 20)
oled.show()     # mostra no display

sinalizador  = True
contador = 0
on = True

while True:
    
    # Liga e desliga o led e incrementa o contador
    if button.value() == True and sinalizador == True:
        led_onboard.value(1)
        oled.fill_rect(0, 16, 16, 16,1)      # desenha um retêngulo preenchido
        contador = contador + 1
        oled.fill_rect(20, 16, 24, 16, 0)   # para apagar o número anterior
        oled.text(str(contador), 20, 20)
        oled.show()
        sinalizador = False
        sleep(0.2)
    if button.value() == True and sinalizador == False:
        led_onboard.value(0)
        oled.fill_rect(0, 16, 16, 16, 0)    # apaga o retângulo anterior
        oled.rect(0, 16, 16, 16, 1)         # desenha um retângulo sem preenchimento
        oled.show()
        sinalizador = True
        sleep(0.2)
    
    # Liga e desliga a tela do display   
    if button_2.value() and on == True:     # desliga a tela
        oled.poweroff()
        on = False
        sleep(0.2)
    if button_2.value() and on == False:    # liga a tela
        oled.poweron()
        on = True
        sleep(0.2)
 
 
 
#         oled.init_display()
#         oled.fill(0) #Preenchimento com 0 ou 1
#         oled.text(" 3DostoProjects",2,4) #Texto e posição(x,y)
#         oled.text(str(contador),20,20)
#         oled.rect(0,0,128,15,1)
#         oled.fill_rect(0,16,16,16,1)
#         oled.show() #Mostra no display

#         oled.poweron()
#         oled.poweroff()
#         oled.invert(1)
#         oled.pixel(50,50,1)    #(x, y, cor)
#         oled.line(55,55,128,64,1)    #(x1, y1, x2, y2, cor)
#         oled.hline(0,60,128,1)    #(x, y, w, cor)
#         oled.vline(100, 20, 40, 1)     #(x, y, w, cor)
