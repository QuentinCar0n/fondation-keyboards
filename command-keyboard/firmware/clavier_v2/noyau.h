// Logique du clavier, sans matériel : se teste sur un ordinateur (../tests/essais.cpp).
#pragma once
#include <stdint.h>
#include <string.h>

enum Touche : uint8_t { K1, K2, K3, K4, K5, K6, AG1, AG2, AG3, AG4, CLIC, NB_TOUCHES };
enum Etat : uint8_t { ETEINT = 0, EN_COURS = 1, ATTEND = 2, TERMINE = 3, ARRETE = 4 };

constexpr uint8_t MODIFS = 0x01 | 0x02 | 0x04;                    // Ctrl, Maj, Option à gauche
// F13, F16 à F20, puis 1 à 4, puis Fin. Voir ../../docs/firmware.md.
constexpr uint8_t CODES[NB_TOUCHES] = {0x68, 0x6B, 0x6C, 0x6D, 0x6E, 0x6F, 0x1E, 0x1F, 0x20, 0x21, 0x4D};

// Un appui franc donne un seul ordre, même long. Réarmé après 15 ms de repos.
struct Rebond {
  static constexpr uint32_t DUREE = 15;
  bool stable = false, brut = false; uint32_t depuis = 0;
  bool appui(bool presse, uint32_t t) {
    if (presse != brut) { brut = presse; depuis = t; }
    if (brut == stable || t - depuis < DUREE) return false;
    stable = brut; return stable;
  }
};

// Molette : table des transitions. Un rebond avance puis recule, donc s'annule.
struct Molette {
  static constexpr int8_t PAR_CRAN = 2;                          // EC11E 30 crans, 15 impulsions : à confirmer sur pièce
  uint8_t avant = 3; int8_t reste = 0;
  int8_t lire(bool a, bool b) {
    static const int8_t T[16] = {0, -1, 1, 0, 1, 0, 0, -1, -1, 0, 0, 1, 0, 1, -1, 0};
    uint8_t n = (a ? 2 : 0) | (b ? 1 : 0); reste += T[avant << 2 | n]; avant = n;
    if (n != 3 && n != 0) return 0;                              // on ne compte qu'aux positions stables
    int8_t c = reste / PAR_CRAN; reste -= c * PAR_CRAN; return c;
  }
};

struct Rvb { uint8_t r, v, b; };

struct Lumieres {
  static constexpr uint32_t PERIME = 10000;                      // jamais de lumière périmée
  static constexpr uint32_t LIMITE_MA = 40, MA_CANAL = 12;       // SK6812MINI-E, 12 mA par couleur à fond
  Etat etat[4] = {}; uint32_t recu = 0; bool valide = false;
  bool recevoir(const uint8_t* d, size_t n, uint32_t t) {
    if (n != 4) return false;
    for (int i = 0; i < 4; i++) if (d[i] > ARRETE) return false;
    for (int i = 0; i < 4; i++) etat[i] = Etat(d[i]);
    recu = t; valide = true; return true;
  }
  void couper() { valide = false; }
  static uint32_t triangle(uint32_t t, uint32_t p) { uint32_t x = t % p, h = p / 2; return (x < h ? x : p - x) * 255 / h; }
  void calculer(uint32_t t, Rvb s[4]) {
    if (valide && int32_t(t - recu) >= int32_t(PERIME)) valide = false;
    for (int i = 0; i < 4; i++) {
      Rvb c = {0, 0, 0};
      if (valide) switch (etat[i]) {
        case EN_COURS: { uint32_t k = 80 + triangle(t, 3000) * 175 / 255; c = {0, uint8_t(60 * k / 255), uint8_t(255 * k / 255)}; break; }
        case ATTEND: if (t % 1000 < 600) c = {255, 95, 0}; break;
        case TERMINE: c = {0, 200, 45}; break;
        case ARRETE: c = {230, 12, 6}; break;
        default: break;
      }
      s[i] = c;
    }
    limiter(s);
  }
  static uint32_t somme(const Rvb s[4]) { uint32_t n = 0; for (int i = 0; i < 4; i++) n += s[i].r + s[i].v + s[i].b; return n; }
  static void limiter(Rvb s[4]) {
    const uint32_t max = LIMITE_MA * 255 / MA_CANAL, n = somme(s);
    if (n <= max) return;
    for (int i = 0; i < 4; i++) { s[i].r = s[i].r * max / n; s[i].v = s[i].v * max / n; s[i].b = s[i].b * max / n; }
  }
};

// Ouverture au jumelage : Accepter et Refuser tenus 5 s ensemble.
struct Jumelage {
  static constexpr uint32_t DUREE = 5000;
  uint32_t debut = 0; bool tenu = false, fait = false;
  bool demande(bool a, bool r, uint32_t t) {
    if (!(a && r)) { tenu = fait = false; return false; }
    if (!tenu) { tenu = true; debut = t; }
    if (fait || t - debut < DUREE) return false;
    return fait = true;
  }
};
