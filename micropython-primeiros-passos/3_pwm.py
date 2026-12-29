# MicroPython no Pico: primeiros passos
# Dostoiewsky Carvalho | DostoLab Tecnologia LTDA | https://dostolab.com.br
# Licença: veja o arquivo LICENSE

# Configura uma saída PWM (GPIO0) e usa para acender o led da placa (GPIO25)
# Faz as conversões para mostrar os valores de tensão e percentuais do PWM.
# Interessante ver a onda quadrada gerada na saída (GPIO0) no Osciloscópio

from machine import Pin
from time import sleep

# Instancia e configura o objeto
saida_pwm = machine.PWM(Pin(0))
saida_pwm.freq(1000)    # seta a frequência

# Instancia e configura o objeto
led_onboard = machine.PWM(Pin(25))

conversion_factor = 3.3 / 65535  # fator de conversão de valor analógico (16 bits) para tensão

while True :
    for valor in range(0, 65535, 10) :   # (star, stop, step)
        saida_pwm.duty_u16(valor)       # saída_pwm recebe o incremento (poderia usar aqui o valor de um potenciomêtro)
        led_onboard.duty_u16(valor)     # led recebe valor
        tensão =  valor * conversion_factor    # converte o valor analógico em tensão (0~3.3V)
        valor = valor * 100 / 65535                  # converte o valor analógico em porcentagem (0~100%)
        print('Duty Cycle: ' + str(round(valor))+'%' + '  -  Tensão: ' + str(round(tensão,1)) + 'V')
        sleep(0.001)
