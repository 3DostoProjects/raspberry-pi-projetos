# Jogo espacial no Pico

Nave que voa sobre um céu em movimento, com inimigo animado.

## Objetivo

Estudar fundo em movimento e animação quadro a quadro no Pico.

## Material

- Raspberry Pi Pico
- Display Waveshare Pico-LCD-1.3 (240x240, com joystick e botões)

## Ligações

| Componente | Pino |
| --- | --- |
| Botões A, B, X e Y | 15, 17, 19 e 21 |
| Cima, baixo, esquerda, direita | 2, 18, 16 e 20 |
| Centro do joystick | 3 |
| Display MOSI, SCLK, CS, DC, RST | 11, 10, 9, 8 e 12 |

## Bibliotecas

As bibliotecas não acompanham o projeto. Instale pelos links oficiais:

- [TFT_eSPI](https://github.com/Bodmer/TFT_eSPI)

## Como usar

1. Na TFT_eSPI, configure ST7789, 240x240, os pinos da tabela e TFT_SPI_PORT 1.
2. Instale o suporte [arduino-pico](https://github.com/earlephilhower/arduino-pico) e carregue o código.
3. Aperte A para começar.

## Observações

As figuras do jogo foram redesenhadas para esta publicação, porque as originais eram imagens de terceiros.

## Créditos

O fundo em movimento parte de um exemplo do canal Volos Projects ([VolosR no GitHub](https://github.com/VolosR/SpaceWars)).

## Licença

O arquivo [LICENSE](../LICENSE) vale **só para a minha parte** deste projeto. Os trechos de Volos Projects continuam sendo dos seus autores e não estão cobertos por essa licença. Para usar esses trechos fora do estudo, consulte o autor original.

---

**Dostoiewsky Carvalho** | [DostoLab Tecnologia LTDA](https://dostolab.com.br)
