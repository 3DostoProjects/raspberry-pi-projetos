# Relógio em papel eletrônico
# Dostoiewsky Carvalho | DostoLab Tecnologia LTDA | https://dostolab.com.br
# Licença: veja o arquivo LICENSE

import subprocess
import requests
from datetime import datetime
from time import sleep
from lib.waveshare_epd import epd2in13_V4
from PIL import Image, ImageDraw, ImageFont
import os

pic_dir = 'pic'

# Inicialize o display e-ink
epd_disp = epd2in13_V4.EPD()
epd_disp.init()

# Limpe o display
epd_disp.Clear(255)

# Obtenha a largura e altura do display
w = epd_disp.height
h = epd_disp.width

# Defina as fontes
top_font = ImageFont.truetype(os.path.join(pic_dir, 'Avenir Next.ttc'), 18)
bottom_font = ImageFont.truetype(os.path.join(pic_dir, 'Avenir Next.ttc'), 16)
time_font = ImageFont.truetype(os.path.join(pic_dir, 'Avenir Next.ttc'), 20)

# Atualize a hora via NTP
subprocess.run(["sudo", "ntpdate", "pool.ntp.br"])

# Função para exibir as horas no display
def display_time():
    # Crie uma nova imagem de fundo
    image = Image.new(mode='1', size=(w, h), color=255)
    draw = ImageDraw.Draw(image)

    # Desenhe os textos "Hello World! e ...
    draw.text((75, 0), 'Hello World!', font=top_font, fill=0, align='left')
    draw.text((105, 100), '@dostojf', font=bottom_font, fill=0, align='left')
    draw.text((200, 105), 'Pi', font=None, fill=0, size=1)
    draw.text((30, 105), 'e-Ink', font=None, fill=0, size=1)
    
    # Carregue a imagem
    raspberry = Image.open(os.path.join(pic_dir, 'raspberry.bmp'))
    wifi = Image.open(os.path.join(pic_dir, 'wifi.bmp'))
    bateria = Image.open(os.path.join(pic_dir, 'bateria.bmp'))
    instagram20 = Image.open(os.path.join(pic_dir, 'instagram20.bmp'))
    
    # Cole a imagem na imagem de fundo
    image.paste(raspberry, (100, 30))
    image.paste(wifi, (32, 30))
    image.paste(bateria, (190, 30))
    image.paste(instagram20, (80, 100))

    # Obtenha as horas atuais
    current_time = datetime.now().strftime("%H:%M")
    current_date = datetime.now().strftime("%d/%m")
    horas = f"{current_time}"
    data = f"{current_date}"
    
    # Desenhe a mensagem no display
    draw.text((20, 60), horas, font=time_font, fill=0)
    draw.text((175, 60), data, font=time_font, fill=0)

    # Converta a imagem para o formato correto e atualize o display
    epd_disp.display(epd_disp.getbuffer(image.rotate(180)))
    
    # Converta a imagem para o formato correto e atualize o display
    # epd_disp.display(epd_disp.getbuffer(image))

def main():
    # Loop para atualizar as horas a cada minuto
    while True:
        display_time()
        sleep(60)

if __name__ == "__main__":
    main()
