// Clavier Fondation v2, ESP32-S3-WROOM-1-N8R2. Commandes en Bluetooth, USB-C pour l'alimentation et la mise à jour.
// Compiler : voir ../LISEZMOI.md
#include <BLEDevice.h>
#include <BLEHIDDevice.h>
#include <host/ble_store.h>
#include <host/ble_gap.h>
#include "noyau.h"

// Broches : tirées de carte/conception.py, vérifiées par ../essais/broches.py
constexpr uint8_t BROCHE[NB_TOUCHES] = {14, 13, 12, 11, 10, 18, 21, 47, 48, 0, 17};
constexpr uint8_t ROT_A = 16, ROT_B = 15, LED = 38;

static uint8_t CARTE_HID[] = {
  0x05,0x01, 0x09,0x06, 0xA1,0x01, 0x85,0x01,                                       // clavier, rapport 1
  0x05,0x07, 0x19,0xE0, 0x29,0xE7, 0x15,0x00, 0x25,0x01, 0x75,0x01, 0x95,0x08, 0x81,0x02,
  0x75,0x08, 0x95,0x01, 0x81,0x01,
  0x05,0x07, 0x19,0x00, 0x2A,0xFF,0x00, 0x15,0x00, 0x26,0xFF,0x00, 0x75,0x08, 0x95,0x06, 0x81,0x00, 0xC0,
  0x05,0x01, 0x09,0x02, 0xA1,0x01, 0x85,0x02, 0x09,0x01, 0xA1,0x00,                 // souris, rapport 2 : roue seule
  0x05,0x09, 0x19,0x01, 0x29,0x03, 0x15,0x00, 0x25,0x01, 0x75,0x01, 0x95,0x03, 0x81,0x02, 0x75,0x05, 0x95,0x01, 0x81,0x01,
  0x05,0x01, 0x09,0x30, 0x09,0x31, 0x09,0x38, 0x15,0x81, 0x25,0x7F, 0x75,0x08, 0x95,0x03, 0x81,0x06, 0xC0, 0xC0,
  0x06,0x60,0xFF, 0x09,0x01, 0xA1,0x01, 0x85,0x03,                                  // Fondation, rapport 3 : 4 états reçus
  0x09,0x02, 0x15,0x00, 0x25,0x04, 0x75,0x08, 0x95,0x04, 0x91,0x02, 0xC0};

static BLECharacteristic *clavier, *souris;
static volatile bool relie = false;
static volatile uint16_t lien = 0;
static bool ouvert = false;                       // jumelage permis
static portMUX_TYPE verrou = portMUX_INITIALIZER_UNLOCKED;
static Lumieres lum; static Rebond reb[NB_TOUCHES]; static Molette mol; static Jumelage jum;
static bool essai_usine = false;
static volatile int32_t crans = 0;

static int jumeles() { int n = 0; ble_store_util_count(BLE_STORE_OBJ_TYPE_PEER_SEC, &n); return n; }

struct Serveur : BLEServerCallbacks {
  void onDisconnect(BLEServer*) override {
    relie = false; portENTER_CRITICAL(&verrou); lum.couper(); portEXIT_CRITICAL(&verrou); BLEDevice::startAdvertising();
  }
};
struct Securite : BLESecurityCallbacks {
  bool onSecurityRequest() override { return true; }
  void onAuthenticationComplete(ble_gap_conn_desc* d) override {
    if (!d->sec_state.encrypted || !d->sec_state.bonded) { ble_gap_terminate(d->conn_handle, BLE_ERR_AUTH_FAIL); return; }
    if (!ouvert && jumeles() > 1) {               // un second ordinateur, sans le geste de jumelage : refusé et oublié
      ble_store_util_delete_peer(&d->peer_id_addr); ble_gap_terminate(d->conn_handle, BLE_ERR_AUTH_FAIL); return;
    }
    ouvert = false; lien = d->conn_handle; relie = true;
  }
};
struct Etats : BLECharacteristicCallbacks {
  void onWrite(BLECharacteristic* c) override {
    if (!relie) return;
    portENTER_CRITICAL(&verrou); lum.recevoir(c->getData(), c->getLength(), millis()); portEXIT_CRITICAL(&verrou);
  }
};

static void envoyerTouche(uint8_t code) {         // appui puis relâche : un seul ordre
  if (!relie) return;
  uint8_t r[8] = {MODIFS, 0, code, 0, 0, 0, 0, 0}; clavier->setValue(r, 8); clavier->notify(); delay(12);
  memset(r, 0, 8); clavier->setValue(r, 8); clavier->notify();
}
static void envoyerRoue(int8_t n) {
  if (!relie || !n) return;
  uint8_t r[4] = {0, 0, 0, uint8_t(n)}; souris->setValue(r, 4); souris->notify();
}
static void allumer(const Rvb s[4]) {             // GRB, 800 kHz. La chaîne commence par D4 : on envoie l'agent 4 d'abord
  rmt_data_t d[96]; int k = 0;
  for (int i = 3; i >= 0; i--) {
    uint32_t x = uint32_t(s[i].v) << 16 | uint32_t(s[i].r) << 8 | s[i].b;
    for (int b = 23; b >= 0; b--, k++) { bool u = x >> b & 1; d[k].level0 = 1; d[k].duration0 = u ? 6 : 3; d[k].level1 = 0; d[k].duration1 = u ? 6 : 9; }
  }
  rmtWrite(LED, d, 96, 10);
}
static void IRAM_ATTR tourner() {
  portENTER_CRITICAL_ISR(&verrou); crans += mol.lire(digitalRead(ROT_A), digitalRead(ROT_B)); portEXIT_CRITICAL_ISR(&verrou);
}

void setup() {
  setCpuFrequencyMhz(80);                         // moins de courant, assez pour la radio
  Serial.begin(115200);
  for (uint8_t b : BROCHE) pinMode(b, INPUT_PULLUP);
  pinMode(ROT_A, INPUT); pinMode(ROT_B, INPUT);
  rmtInit(LED, RMT_TX_MODE, RMT_MEM_NUM_BLOCKS_2, 10000000);
  Rvb noir[4] = {}; allumer(noir);
  mol.avant = digitalRead(ROT_A) << 1 | digitalRead(ROT_B);
  attachInterrupt(ROT_A, tourner, CHANGE); attachInterrupt(ROT_B, tourner, CHANGE);

  BLEDevice::init("Clavier Fondation");
  BLEDevice::setSecurityCallbacks(new Securite());
  BLESecurity::setAuthenticationMode(true, false, true);
  BLESecurity::setCapability(ESP_IO_CAP_NONE);
  BLESecurity::setForceAuthentication(true);
  auto* srv = BLEDevice::createServer(); srv->setCallbacks(new Serveur());
  auto* hid = new BLEHIDDevice(srv);
  clavier = hid->inputReport(1); souris = hid->inputReport(2); hid->outputReport(3)->setCallbacks(new Etats());
  hid->manufacturer("Fondation"); hid->pnp(0x02, 0x303A, 0x8001, 0x0200); hid->hidInfo(0, 0x02);
  hid->reportMap(CARTE_HID, sizeof CARTE_HID); hid->startServices(); hid->setBatteryLevel(100);
  auto* pub = BLEDevice::getAdvertising(); pub->setAppearance(HID_KEYBOARD); pub->addServiceUUID(hid->hidService()->getUUID()); pub->start();
  ouvert = jumeles() == 0;
}

void loop() {
  const uint32_t t = millis();
  if (Serial.available()) { char c = Serial.read(); if (c == 'T') { essai_usine = true; Serial.println("ESSAI rev B1"); } else if (c == 'F') essai_usine = false; }

  for (uint8_t i = 0; i < NB_TOUCHES; i++) if (reb[i].appui(digitalRead(BROCHE[i]) == LOW, t)) {
    if (essai_usine) Serial.printf("TOUCHE %u\n", i + 1); else envoyerTouche(CODES[i]);
  }
  if (jum.demande(reb[K1].stable, reb[K6].stable, t)) {
    if (relie) ble_gap_terminate(lien, BLE_ERR_REM_USER_CONN_TERM);
    ble_store_clear(); ouvert = true;             // l'ancien ordinateur est oublié
  }
  portENTER_CRITICAL(&verrou); int32_t n = crans; crans = 0; portEXIT_CRITICAL(&verrou);
  if (n) { if (essai_usine) Serial.printf("MOLETTE %ld\n", long(n)); else envoyerRoue(int8_t(constrain(n, -127, 127))); }

  static uint32_t image = 0;
  if (t - image >= 33) {
    image = t; Rvb s[4];
    if (essai_usine) { uint8_t k = t / 700 % 3; for (auto& x : s) x = {uint8_t(k == 0 ? 60 : 0), uint8_t(k == 1 ? 60 : 0), uint8_t(k == 2 ? 60 : 0)}; }
    else if (ouvert) { uint8_t v = Lumieres::triangle(t, 1500) / 6; for (auto& x : s) x = {v, v, v}; }
    else { portENTER_CRITICAL(&verrou); lum.calculer(t, s); portEXIT_CRITICAL(&verrou); }
    allumer(s);
  }
  delay(1);
}
