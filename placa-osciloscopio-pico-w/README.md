# Placa de osciloscópio com Pico W

Esquema e desenho da placa de um osciloscópio que mostra o sinal no celular.

## Objetivo

Montar um osciloscópio de bolso com escalas de 1x, 10x e 100x.

## Material

- Raspberry Pi Pico W
- 2 chaves DIP de 2 posições
- Resistores: 2 de 1k, 3 de 100k, 2 de 1M, 1 de 10M e 1 de 10k
- Barras de pinos

## Ligações

| Componente | Pino |
| --- | --- |
| Entrada do sinal | GP26 (ADC) |
| Sinal de teste de 1 kHz | GP22 |
| Alimentação | 1,8 a 5,5 V no VSYS |

## Bibliotecas

Não usa bibliotecas.

## Como usar

1. Grave no Pico W o firmware oficial Scoppy.
2. Instale o aplicativo Scoppy no celular Android.
3. Monte o circuito pelo esquema e escolha a escala nas chaves.

## Observações

Não ligue na rede elétrica. A entrada é só para sinais de baixa tensão.

O arquivo de fabricação (Gerber) não acompanha porque a versão guardada tem um e-mail pessoal impresso na placa.

## Imagens

![Esquema do circuito](imagens/esquema.png)

![Desenho da placa](imagens/placa.png)

## Créditos

O firmware e o aplicativo são o [Scoppy](https://github.com/fhdm-dev/scoppy), da FHDM. A ideia do divisor de tensão vem de um vídeo sobre osciloscópio caseiro com Raspberry Pi Pico. O esquema e a placa são meus.

---

**Dostoiewsky Carvalho** | [DostoLab Tecnologia LTDA](https://dostolab.com.br)
