/*
 * Placa de testes com 20 LEDs
 * Dostoiewsky Carvalho | DostoLab Tecnologia LTDA | https://dostolab.com.br
 * Licença: veja o arquivo LICENSE
 */

//TODOS OS PINOS DA PLACA ALL PINS
#include "pins.h"

unsigned long int tempoAnt1 = 0;

// CORE 0
void setup() {
  for (int i = 0; i < 20; i++) {
    pinMode(led[i], OUTPUT);
    digitalWrite(led[i], LOW);
  }
}  //end setup core 0

// CORE 0
void loop() {
  //LIGA OS LEDS EM SEQUENCIA COM O TEMPO EM FUNÇÃO DO
  //AJUSTE DO POTENCIOMETRO
  for (int i = 0; i < 20; i++) {
    digitalWrite(led[i], HIGH);
    delay(analogRead(ADC));
    digitalWrite(led[i], LOW);
    delay(analogRead(ADC));
  }
}  //end loop core 0


// CORE 1
void setup1() {

  pinMode(ledpico, OUTPUT);
  pinMode(k1, INPUT_PULLUP);
  pinMode(k2, INPUT_PULLUP);
  pinMode(k3, INPUT_PULLUP);
  pinMode(k4, INPUT_PULLUP);
  pinMode(k5, INPUT_PULLUP);

  //CONFIGURA TODOS OS LEDS COMO OUTPUT
  //for (int i = 0; i < 20; i++)
  //pinMode(led[i], OUTPUT);

}  //end setup core 1

// CORE 1
void loop1() {

  if (millis() - tempoAnt1 > 300) {
    tempoAnt1 = millis();
    digitalWrite(ledpico, !digitalRead(ledpico));
  }
  if (BOOTSEL)
    while (BOOTSEL) delay(1);  //pausa o ledpico enquanto pressionado

  //SE PRESSIONAR K1 LIGA TODOS OS LEDS
  //DA CONFLITO JUNTO COM O CODIGO SEQUENCIAL DE LEDS (CORE 0)
  /* 
  if (digitalRead(k1) == 0)
    for (int i = 0; i < 20; i++)
      digitalWrite(led[i], HIGH);

  else
    for (int i = 0; i < 20; i++)
      digitalWrite(led[i], LOW);
*/
}  //end loop core 1
