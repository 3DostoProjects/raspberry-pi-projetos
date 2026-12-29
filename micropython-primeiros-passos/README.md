# MicroPython no Pico: primeiros passos

Seis exemplos: LED, botão, PWM, encoder, display OLED e leitura analógica.

## Objetivo

Aprender MicroPython com um exemplo curto por assunto.

## Material

- Raspberry Pi Pico
- Display OLED SSD1306 I2C 128x64
- Potenciômetro, botões e encoder KY-040

## Ligações

| Componente | Pino |
| --- | --- |
| OLED SDA e SCL | GP16 e GP17 |
| Botões | GP15 e GP20 |
| Potenciômetro | GP28 |
| Encoder DT, CLK e SW | GP20, GP21 e GP18 |
| Saída PWM | GP0 |
| LED da placa | GP25 |

## Bibliotecas

As bibliotecas não acompanham o projeto. Instale pelos links oficiais:

- [ssd1306 para MicroPython](https://github.com/stlehmann/micropython-ssd1306)

## Como usar

1. Instale o MicroPython no Pico e abra os arquivos no Thonny.
2. Para os exemplos com display, copie o ssd1306.py para o Pico.

## Créditos

O exemplo do encoder segue [este vídeo](https://www.youtube.com/watch?v=SUDu8LW7598).

---

**Dostoiewsky Carvalho** | [DostoLab Tecnologia LTDA](https://dostolab.com.br)
