/*
 * Dois núcleos e botão BOOTSEL
 * Dostoiewsky Carvalho | DostoLab Tecnologia LTDA | https://dostolab.com.br
 * Licença: veja o arquivo LICENSE
 */

/* AO PRESSIONAR o BOOTSEL ACENDE o LED  DA PLACA  */
/* IMPRIME A TEMPERATURA DO CORE E PISCA LEDS*/
/* Core 0 */
bool estadoLed = 0;
int c = 0;                  //contador ao pressionar boostsel
/* Core 1 */
int led[] = {2, 3, 4};      //pinos 4, 5, e 6
const int blue = 10;        //led azul
unsigned long long int tempo = 0;
unsigned long long int tempo1 = 0;
int number=0;               //switch (case)
/**********************************************************/
/* CORE 0 */
void setup() {
  
  pinMode(25, OUTPUT);      //LED_BUILTIN
  digitalWrite(25, LOW);
  Serial.begin(115200);
  delay(3000);
  Serial.println("I dare you to hit the BOOTSEL button...");

} //end setup core 0

void loop() {
  
  if (BOOTSEL) {
    Serial.printf("\a\aYou pressed BOOTSEL %d times!\n", ++c);
     // Enquanto BOOTSEL estiver pressionado aguarda
     while (BOOTSEL) {
     delay(1);
    }
    Serial.printf("Core temperature: %2.1fC\n", analogReadTemp());
    digitalWrite(25, !digitalRead(25));
    estadoLed = digitalRead(25);
      if(estadoLed == 1)
        {
          Serial.printf("Estado do LED: %d", estadoLed);
          Serial.printf(" <LIGADO>\n\n");
        } else 
            { 
               Serial.printf("Estado do LED: %d", estadoLed);
               Serial.printf(" <DESLIGADO>\n\n");
            }
   
  } //end if
} //end loop core 0
/**********************************************************/
/**********************************************************/
/* CORE 1 */
void setup1()
{
  pinMode(blue, OUTPUT);
  
  for(int i=0; i<=2; i++)
  {
     pinMode(led[i], OUTPUT);
  }
  
} //end setup core 1

void loop1()
{
  if(millis()-tempo1>300)
  {
    tempo1=millis();
    leds(); 
  }
  
  if(millis()-tempo>150)
  {
    tempo=millis();
    digitalWrite(blue, !digitalRead(blue));
  }
   
} //end loop core 1
/**********************************************************/
void leds()   //liga um led de cada vez e depois apaga 
{
    switch(number)
    {
      case 0: digitalWrite(led[0], !digitalRead(led[0]));
      number=1;
      break;

      case 1: digitalWrite(led[1], !digitalRead(led[1]));
      number=2;
      break;

      case 2: digitalWrite(led[2], !digitalRead(led[2]));
      number=0;
      break;
    }

} //end void leds
