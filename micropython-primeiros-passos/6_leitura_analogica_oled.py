# MicroPython no Pico: primeiros passos
# Dostoiewsky Carvalho | DostoLab Tecnologia LTDA | https://dostolab.com.br
# Licença: veja o arquivo LICENSE

# Código em MicroPython que lê e exibe no display Oled 128x64 os valores de tensão
# aplicados através de um potênciometro na entrada analógica (28) e a temperatura (4).
# Também liga e desliga a tela do display Oled e o led da placa através de um botão
# na GPIO15.

from machine import Pin, I2C
from ssd1306 import SSD1306_I2C
from time import sleep


# Escolha dos pinos do I2C
i2c = I2C(0, sda=Pin(16) ,scl=Pin(17) ,freq=100000)

# Criar e instanciar um objeto oled
oled = SSD1306_I2C(128, 64, i2c)

# Criar e intanciar o objeto led
led_onboard = Pin(25, Pin.OUT)

# Criar e instanciar o objeto botão e resistor pull_down
button = Pin(15, Pin.OUT, Pin.PULL_DOWN)

# Criar e instanciar o objeto adc
adc = machine.ADC(28)
conversion_factor = 3.3 / (65535)     # 16 bits (2^16=65535)

# Criar e instanciar o objeto temp
temp = machine.ADC(4)    # pino que se faz a leitura do sensor de temperatura interna

# Inicialização do Display
oled.init_display()
oled.fill(0)                                         # preenchimento com 0 ou 1
oled.text(" 3DostoProjects", 2, 4)    # texto e posição(x,y)
oled.rect(0, 0, 128, 15, 1)                # retângulo em torno do texto
oled.text('ADC: ', 0, 25)
oled.show()     # mostra no display

# variável booleana para condição do botão
on = True

# Loop infinito
while True:  
    
     # Temperatura
    temperatura = temp.read_u16() * conversion_factor    # conversão do valor analógico em tensão 
    temperatura = 27 - (temperatura - 0.706) / 0.001721    # fórmula para conversão do valor variação tensão em temperatura
    
    # Tensão
    valor = adc.read_u16() * conversion_factor    # lê valor analogico em adc e converte para tensão
    
    # Exibe na Shell
    print('ADC: ', str(round(valor, 2)), 'V')             # converte para string e arredonda para 2 casas decimais
    print('Temp: ', str(round(temperatura, 2)), 'V')
    
    # Exibe no display Oled
    oled.fill_rect(35, 25, 60, 40, 0)                          # retângulo preto apaga o valor anterior
    oled.text(str(round(valor, 2)) + 'V', 35, 25)      # converte para string e arredonda para 2 casas decimais
    
    oled.fill_rect(20, 50, 90, 70, 0)                                                     # retângulo preto apaga o valor anterior
    oled.text('Temp:' + str(round(temperatura, 1)) + 'C', 20, 50)       # converte para string e arredonda para 1 casa decimal
    
    oled.show() 
    sleep(0.3)
  
   
    # Liga e desliga a tela do display   
    if button.value() and on == True:     # desliga a tela
        oled.poweroff()
        led_onboard.value(1)    # liga o led da placa
        on = False
        sleep(0.2)
    if button.value() and on == False:    # liga a tela
        oled.poweron()
        led_onboard.value(0)    # desliga o led da placa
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
