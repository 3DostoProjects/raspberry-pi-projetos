# Dois núcleos e botão BOOTSEL

Um núcleo lê o botão e a temperatura do chip. O outro pisca os LEDs.

## Objetivo

Usar os dois núcleos do Pico e aproveitar o botão BOOTSEL como entrada.

## Material

- Raspberry Pi Pico
- 4 LEDs com resistores

## Ligações

| Componente | Pino |
| --- | --- |
| LEDs em sequência | GP2, GP3 e GP4 |
| LED azul | GP10 |
| LED da placa | GP25 |

## Bibliotecas

Não precisa instalar bibliotecas além das que já vêm com a placa.

## Como usar

1. Instale o suporte ao Pico de Earle Philhower ([arduino-pico](https://github.com/earlephilhower/arduino-pico)) na Arduino IDE.
2. Carregue o código e abra o Monitor Serial em 115200.

---

**Dostoiewsky Carvalho** | [DostoLab Tecnologia LTDA](https://dostolab.com.br)
