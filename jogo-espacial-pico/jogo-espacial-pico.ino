/*
 * Jogo espacial no Pico
 * Dostoiewsky Carvalho | DostoLab Tecnologia LTDA | https://dostolab.com.br
 * Licença: o arquivo LICENSE vale só para a minha parte.
 * Há trechos de terceiros, creditados no README desta pasta.
 */

#include <TFT_eSPI.h>
#include "logoDosto.h"
#include "fundo.h"
#include "orangeShip.h"
#include "enemy.h"

TFT_eSPI tft = TFT_eSPI();
TFT_eSprite bgSprite = TFT_eSprite(&tft);
TFT_eSprite enemySprite = TFT_eSprite(&tft);
TFT_eSprite orangeShipSprite = TFT_eSprite(&tft);
TFT_eSprite text1 = TFT_eSprite(&tft);

// PINOS DA PLACA DO DISPLAY TFT 1.3/PICO
#define A 15
#define B 17
#define X 19
#define Y 21
#define UP 2
#define DOWN 18
#define LEFT 16
#define RIGHT 20
#define CTRL 3
//BOOTSEL 
//LED BUILTIN 25

/* Variáveis do Background Scroll */
int imageW = 480;
int imageH = 480;
int screenW = 240;
int screenH = 240;
int m = imageW;
int start = 1;
unsigned short imageS[57600] = { 0 };  // edit this screenW * screenH
int pos = 0;
int x = 0;
int y = 30;
int changeX = 1;
int changeY = 1;

int xorange = 100;
int yorange = 100;
int xenemy = 0;
int yenemy = 0;

unsigned long int tempoAnt1 = 0;

int frameC = 0;   //enemy é um gif
int frameC3 = 0;  //orangeShip gif
int frameC2 = 0;

void drawBackground();

// CORE 0
void setup() {

  pinMode(A, INPUT_PULLUP);
  pinMode(B, INPUT_PULLUP);
  pinMode(X, INPUT_PULLUP);
  pinMode(Y, INPUT_PULLUP);
  pinMode(UP, INPUT_PULLUP);
  pinMode(DOWN, INPUT_PULLUP);
  pinMode(LEFT, INPUT_PULLUP);
  pinMode(RIGHT, INPUT_PULLUP);
  pinMode(CTRL, INPUT_PULLUP);

  tft.init();
  tft.setRotation(1);
  tft.setSwapBytes(true);
  tft.fillScreen(TFT_BLACK);

  bgSprite.setSwapBytes(true);
  bgSprite.createSprite(240, 240);

  enemySprite.createSprite(68, 68);       //enemy
  orangeShipSprite.createSprite(68, 51);  //orangeShip

  text1.createSprite(100, 20);
  text1.setTextColor(0xF76F, TFT_BLACK);

  tft.pushImage(0, 0, 240, 240, logo);  //tela inicial

  while (digitalRead(A) == 1) {};  //loop infinito - pressione (a) para continuar


}  //end setup core 0

void loop() {

  drawBackground();  //função scroll


  /* DESLOCAMENTO DO ENEMY */

  if (digitalRead(UP) == 0)
    yenemy = yenemy - 3;

  if (digitalRead(DOWN) == 0)
    yenemy = yenemy + 3;

  if (digitalRead(LEFT) == 0)
    xenemy = xenemy - 3;

  if (digitalRead(RIGHT) == 0)
    xenemy = xenemy + 3;

  if (yenemy > 240 || yenemy < -68) {  // se sair da tela aparece em outra posição aleatoria
    yenemy = random(0, 172);
    xenemy = random(0, 172);
  }

  if (xenemy > 240 || xenemy < -68) {  // se sair da tela aparece em outra posição aleatoria
    xenemy = random(0, 172);
    yenemy = random(0, 172);
  }

  /* COMO MANIPULAR O GIF ENEMY */
  frameC++;                                              //inicia a contagem
  for (int i = 0; i < 8; i++)                            //para criar um loop
    enemySprite.pushImage(0, 0, 68, 68, logo2[frameC]);  //numeros de quadros do gif
  enemySprite.pushToSprite(&bgSprite, xenemy, yenemy, TFT_BLACK);

  /* DESLOCAMENTO DO ORANGESHIP PELOS BOTOES A E B */
  if (digitalRead(X) == 0)  // move y blueShip
    yorange = yorange - 3;


  if (digitalRead(Y) == 0)  // move y blueShip
    yorange = yorange + 3;

  // A cada 3s orangeShip aparece numa posição aleatória
  if (millis() - tempoAnt1 >= 9000) {
    tempoAnt1 = millis();
    xorange = random(0, 172);
    yorange = random(0, 172);
  }
  /* COMO MANIPULAR O GIF ORANGESHIP */
  frameC3++;                                                        //inicia a contagem
  for (int i = 0; i < 8; i++)                                       //para criar um loop
    orangeShipSprite.pushImage(0, 0, 68, 51, orangeShip[frameC3]);  //numeros de quadros do gif
  orangeShipSprite.pushToSprite(&bgSprite, xorange, yorange, TFT_BLACK);

  text1.fillSprite(TFT_BLACK);
  text1.drawString("Temp: " + String(analogReadTemp()) + "C", 0, 0, 2);
  text1.pushToSprite(&bgSprite, xorange - 10, yorange + 55, TFT_BLACK);  //5, 220 //Coordenadas de Text1 = orangeShip

  bgSprite.pushSprite(0, 0);

  if (frameC == framesNumber - 1)  //reinicia a contagem: frameC = 19 (20-1) logo frameC = 0
    frameC = 0;

  if (frameC3 == framesNumber3 - 1)  //reinicia a contagem: frameC3 = 40 (41-1) logo frameC3 = 0
    frameC3 = 0;

}  //end loop core 0


/* FUNÇÃO PARA O SCROLL DO FUNDO DA TELA */
void drawBackground() {
  pos = x + imageW * y;
  start = pos;
  m = screenW + pos;
  for (int i = 0; i < screenW * screenH; i++) {
    if (start % m == 0) {
      start = start + (imageW - screenW);
      m = m + imageW;
    }
    imageS[i] = picture[start];
    start++;
  }
  x = x + changeX;
  if (x == imageW - screenW - 1 || x < 0)
    changeX = changeX * -1;

  y = y + changeY;
  if (y == imageH - screenH - 1 || y < 20)
    changeY = changeY * -1;

  //lcd.pushImage(0,0,screenW,screenH,imageS);
  bgSprite.pushImage(0, 0, screenW, screenH, imageS);

}  // end drawBackground

//----------------------------------------------------
//----------------------------------------------------
//TFT_eSprite blueShipSprite = TFT_eSprite(&tft);

// CORE 1
void setup1() {

  pinMode(25, OUTPUT);
  // blueShipSprite.createSprite(68, 68);  //blueship

}  // end setup core 1

void loop1() {

  digitalWrite(25, !digitalRead(25));
  delay(150);


// frameC2++;
// for (int i = 0; i < 8; i++)
//   blueShipSprite.pushImage(0, 0, 68, 51, blueShip[frameC2]);  //numeros de quadros do gif
// blueShipSprite.pushToSprite(&bgSprite, xorange + 20, yorange + 30, TFT_BLACK);

// if (frameC2 == framesNumber2 - 1)  //reinicia a contagem: frameC3 = 40 (41-1) logo frameC3 = 0
//   frameC2 = 0;

}  // end loop core 1
