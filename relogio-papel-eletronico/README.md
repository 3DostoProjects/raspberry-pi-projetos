# Relógio em papel eletrônico

Mostra hora e data numa tela e-ink de 2,13 polegadas, com início automático.

## Objetivo

Ter um relógio que gasta pouca energia e acerta a hora pela internet.

## Material

- Raspberry Pi Zero W
- Tela Waveshare e-Paper 2.13" V4

## Ligações

| Componente | Pino |
| --- | --- |
| Tela | encaixe direto nos 40 pinos |

## Bibliotecas

As bibliotecas não acompanham o projeto. Instale pelos links oficiais:

- [waveshare_epd](https://github.com/waveshareteam/e-Paper)
- [Pillow](https://github.com/python-pillow/Pillow)

## Como usar

1. Ative o SPI no raspi-config e instale o ntpdate.
2. Baixe a pasta waveshare_epd e coloque em lib/.
3. Crie a pasta pic/ com uma fonte sua e quatro figuras em preto e branco: raspberry.bmp, wifi.bmp, bateria.bmp e instagram20.bmp.
4. Troque o nome da fonte no código pelo da sua.
5. Rode com python3 relogio.py. Para iniciar junto com a placa, siga o arquivo inicio-automatico.md.

## Observações

As figuras e a fonte originais não acompanham porque são marcas e uma fonte comercial de terceiros.

---

**Dostoiewsky Carvalho** | [DostoLab Tecnologia LTDA](https://dostolab.com.br)
