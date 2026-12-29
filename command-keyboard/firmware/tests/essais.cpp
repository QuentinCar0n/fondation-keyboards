#include "../clavier_v2/noyau.h"
#include <cstdio>
#include <set>
static int n = 0, rate = 0;
static void test(const char* nom, bool ok) { n++; rate += !ok; printf("%s %s\n", ok ? "passé  " : "ÉCHOUÉ ", nom); }
int main() {
  { Rebond r; int c = 0; bool s[] = {1,0,1,0,1,1}; uint32_t t = 0; for (bool x : s) c += r.appui(x, t += 2); for (int i = 0; i < 5000; i++) c += r.appui(true, ++t);
    test("appui long avec rebonds : un seul ordre", c == 1); for (int i = 0; i < 20; i++) c += r.appui(false, ++t); for (int i = 0; i < 20; i++) c += r.appui(true, ++t); test("second appui : second ordre", c == 2); }
  { Rebond r; int c = 0; for (int i = 0; i < 10; i++) c += r.appui(true, i); c += r.appui(false, 11); for (int i = 12; i < 60; i++) c += r.appui(false, i); test("parasite de 10 ms : rien", c == 0); }
  { Rebond r; int c = 0; uint32_t t = 0xFFFFFFF0u; for (int i = 0; i < 40; i++) c += r.appui(true, t++); test("retour à zéro de l'horloge", c == 1); }
  int S[4][2] = {{1,1},{0,1},{0,0},{1,0}};
  for (int sens : {1, -1}) { Molette m; int c = 0, p = 0; for (int i = 0; i < 200; i++) { int q = (p + sens + 4) % 4; int* y = S[q]; int* z = S[p];
      c += m.lire(y[0], y[1]); c += m.lire(z[0], z[1]); c += m.lire(y[0], y[1]); p = q; }
    test(sens > 0 ? "molette : 100 crans avec rebonds" : "molette : 100 crans dans l'autre sens", c == 100 * sens || c == -100 * sens); }
  { Molette a, b; int x = 0, y = 0; for (int i = 1; i <= 8; i++) { x += a.lire(S[i%4][0], S[i%4][1]); y += b.lire(S[(8-i)%4][0], S[(8-i)%4][1]); } test("molette : sens opposés, signes opposés", x == -y && x != 0); }
  Rvb s[4]; auto noir = [&] { return Lumieres::somme(s) == 0; };
  { Lumieres l; l.calculer(5, s); test("sans nouvelle : éteint", noir()); uint8_t d[] = {1,2,3,4}; test("états valides acceptés", l.recevoir(d, 4, 100)); l.calculer(200, s); test("quatre états allumés", s[0].b && s[1].r && s[2].v && s[3].r);
    l.calculer(100 + 9999, s); test("allumé avant 10 s", !noir()); l.calculer(100 + 10000, s); test("éteint à 10 s", noir()); l.recevoir(d, 4, 501); l.calculer(500, s); test("message reçu juste après la lecture de l'heure : reste allumé", !noir()); }
  { Lumieres l; uint8_t d[] = {5,0,0,0}, e[] = {3,3,3}; test("état inconnu refusé", !l.recevoir(d, 4, 0)); test("message court refusé", !l.recevoir(e, 3, 0)); }
  { Lumieres l; uint8_t d[] = {3,3,3,3}; l.recevoir(d, 4, 0); l.couper(); l.calculer(1, s); test("liaison perdue : éteint", noir()); }
  { bool ok = true; for (int k = 0; k < 625; k++) { uint8_t d[] = {uint8_t(k%5), uint8_t(k/5%5), uint8_t(k/25%5), uint8_t(k/125)}; Lumieres l; l.recevoir(d, 4, 0); for (uint32_t t = 0; t < 6000; t += 50) { l.calculer(t, s); ok &= Lumieres::somme(s) * 12 <= 40 * 255; } } test("jamais plus de 40 mA, 625 mélanges", ok); }
  { std::set<uint8_t> c(CODES, CODES + NB_TOUCHES); test("onze raccourcis distincts", c.size() == NB_TOUCHES); test("F14 et F15 évitées", !c.count(0x69) && !c.count(0x6A)); }
  { Jumelage j; bool a = false; for (uint32_t t = 0; t < 4999; t++) a |= j.demande(true, true, t); test("jumelage : pas avant 5 s", !a); int c = 0; for (uint32_t t = 4999; t < 9000; t++) c += j.demande(true, true, t); test("jumelage : une fois à 5 s", c == 1); test("une seule touche : rien", !j.demande(true, false, 9999)); }
  printf("%d passés, %d échoués\n", n - rate, rate); return rate != 0;
}
