"""
ORBĪTAS SARGS - mini-spēle ar Pygame

Tu esi tāds mazs pavadonis kura uzdevum savakt tos "orbus" un izvairīties no ienaidnieka

Vadība:
    A / D vai kreisā / labā bulta  - kustība pa orbītu
    W / S vai augšup / lejup bulta - orbītas rādiuss (tuvāk / tālāk no planētas)
    R                              - sākt no jauna
    ESC                            - iziet


"""

import math
import os
import random
import struct
import wave

import pygame

# ----------------------------------------------------------------------
# 1. UZDEVUMS - krāsas un nosaukums
# ----------------------------------------------------------------------
PLATUMS, AUGSTUMS = 800, 600
CENTRS = (PLATUMS // 2, AUGSTUMS // 2)

KRASA_FONS = (10, 12, 32)             
KRASA_PLANETA = (255, 140, 60)      
KRASA_ORBITA = (45, 52, 96)
KRASA_SPELETAJS = (80, 230, 255)      
KRASA_MONETA = (255, 230, 70)         
KRASA_SKERSLIS = (255, 70, 70)        
KRASA_TEKSTS = (235, 235, 245)

# ----------------------------------------------------------------------
# 2. UZDEVUMS - Spēles balanss un mērķis
# ----------------------------------------------------------------------
MERKIS = 10               
ATRUMS_SAKUMA = 1.6          
ATRUMS_PIEAUGUMS = 0.12      
RADIUSA_ATRUMS = 150         
R_MIN, R_MAX = 90, 250       
PLANETAS_RADIUSS = 45


def izveido_skanu(cels):
    """Izveido īsu 'moneta.wav' (skanošs pīkstiens), ja faila vēl nav."""
    if os.path.exists(cels):
        return
    paraugu_biezums = 22050
    ilgums = 0.18
    n = int(paraugu_biezums * ilgums)
    with wave.open(cels, "w") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(paraugu_biezums)
        for i in range(n):
            t = i / paraugu_biezums
            frekvence = 880 + 1100 * (i / n)          # te kipam skana kapj uz augsu
            apjoms = 1.0 - (i / n)                    # pakapeniski pazūd
            vertiba = int(12000 * apjoms * math.sin(2 * math.pi * frekvence * t))
            f.writeframes(struct.pack("<h", vertiba))


def jauna_moneta():
    leņķis = random.uniform(0, 2 * math.pi)
    r = random.randint(R_MIN, R_MAX)
    return (CENTRS[0] + r * math.cos(leņķis), CENTRS[1] + r * math.sin(leņķis))


def jauns_skerslis():
    """Bīstamais šķērslis ar nejaušu pozīciju un ātrumu."""
    skerslis = pygame.Rect(0, 0, 32, 32)
    skerslis.x = random.randint(0, PLATUMS - 32)
    skerslis.y = random.randint(0, AUGSTUMS - 32)
    vx = random.choice([-1, 1]) * random.randint(110, 190)
    vy = random.choice([-1, 1]) * random.randint(110, 190)
    return skerslis, [float(skerslis.x), float(skerslis.y)], [vx, vy]


def main():
    pygame.init()
    ekrans = pygame.display.set_mode((PLATUMS, AUGSTUMS))
    pygame.display.set_caption("Orbītas Sargs - savāc kristālus!")   # 1. uzdevums
    pulkstenis = pygame.time.Clock()

    # ------------------------------------------------------------------
    # 3. UZDEVUMS - Skaņa (B variants)
    # ------------------------------------------------------------------
    mape = os.path.dirname(os.path.abspath(__file__))
    skanas_cels = os.path.join(mape, "moneta.wav")
    izveido_skanu(skanas_cels)
    skana = None
    try:
        pygame.mixer.init()
        skana = pygame.mixer.Sound(skanas_cels)
        skana.set_volume(0.6)
    except pygame.error:
        skana = None   # nav skaņas ierīces - spēle strādā arī bez skaņas

    # ------------------------------------------------------------------
    # 4. UZDEVUMS - Fonti lietotāja norādēm
    # ------------------------------------------------------------------
    liels_fonts = pygame.font.SysFont("Arial", 56, bold=True)
    fonts = pygame.font.SysFont("Arial", 26, bold=True)
    mazais_fonts = pygame.font.SysFont("Arial", 16)

    zvaigznes = [(random.randint(0, PLATUMS), random.randint(0, AUGSTUMS),
                  random.choice([1, 1, 2])) for _ in range(90)]

    def jauna_spele():
        skerslis, poz, atr = jauns_skerslis()
        return {
            "punkti": 0,
            "lenkis": 0.0,
            "radiuss": 170.0,
            "moneta": jauna_moneta(),
            "skerslis": skerslis,
            "skerslis_poz": poz,
            "skerslis_atr": atr,
            "uzvara": False,
            "traila": [],
            "zibsnis": 0.0,      # īss sarkans uzplaiksnījums pēc trieciena
            "laiks": 0.0,
        }

    s = jauna_spele()
    darbojas = True

    while darbojas:
        dt = pulkstenis.tick(60) / 1000.0

        for notikums in pygame.event.get():
            if notikums.type == pygame.QUIT:
                darbojas = False
            elif notikums.type == pygame.KEYDOWN:
                if notikums.key == pygame.K_ESCAPE:
                    darbojas = False
                elif notikums.key == pygame.K_r:
                    s = jauna_spele()

        s["laiks"] += dt
        s["zibsnis"] = max(0.0, s["zibsnis"] - dt)

        if not s["uzvara"]:
            # --- vadība ---
            taustini = pygame.key.get_pressed()
            atrums = ATRUMS_SAKUMA + ATRUMS_PIEAUGUMS * s["punkti"]   # grūtāk ar katru punktu
            if taustini[pygame.K_LEFT] or taustini[pygame.K_a]:
                s["lenkis"] -= atrums * dt
            if taustini[pygame.K_RIGHT] or taustini[pygame.K_d]:
                s["lenkis"] += atrums * dt
            if taustini[pygame.K_UP] or taustini[pygame.K_w]:
                s["radiuss"] += RADIUSA_ATRUMS * dt
            if taustini[pygame.K_DOWN] or taustini[pygame.K_s]:
                s["radiuss"] -= RADIUSA_ATRUMS * dt
            s["radiuss"] = max(R_MIN, min(R_MAX, s["radiuss"]))

            sx = CENTRS[0] + s["radiuss"] * math.cos(s["lenkis"])
            sy = CENTRS[1] + s["radiuss"] * math.sin(s["lenkis"])
            speletajs = pygame.Rect(0, 0, 22, 22)
            speletajs.center = (sx, sy)

            s["traila"].append((sx, sy))
            if len(s["traila"]) > 22:
                s["traila"].pop(0)

            # --- kristāla savākšana ---
            mx, my = s["moneta"]
            if math.hypot(sx - mx, sy - my) < 20:
                s["punkti"] += 1
                if skana:
                    skana.play()
                s["moneta"] = jauna_moneta()
                if s["punkti"] >= MERKIS:
                    s["uzvara"] = True

            # --- bīstamais šķērslis: kustas, atlec no malām ---
            poz, atr, skerslis = s["skerslis_poz"], s["skerslis_atr"], s["skerslis"]
            poz[0] += atr[0] * dt
            poz[1] += atr[1] * dt
            if poz[0] <= 0 or poz[0] >= PLATUMS - skerslis.width:
                atr[0] = -atr[0]
                poz[0] = max(0, min(PLATUMS - skerslis.width, poz[0]))
            if poz[1] <= 0 or poz[1] >= AUGSTUMS - skerslis.height:
                atr[1] = -atr[1]
                poz[1] = max(0, min(AUGSTUMS - skerslis.height, poz[1]))
            skerslis.x, skerslis.y = int(poz[0]), int(poz[1])

            # --- sadursme ar šķērsli: -1 punkts un šķērslis pārlec citur ---
            if speletajs.colliderect(skerslis) and s["punkti"] > 0:
                s["punkti"] -= 1
                s["zibsnis"] = 0.25
                poz[0] = float(random.randint(0, PLATUMS - 32))
                poz[1] = float(random.randint(0, AUGSTUMS - 32))
                skerslis.x, skerslis.y = int(poz[0]), int(poz[1])

        # ------------------------------------------------------------------
        # Zīmēšana
        # ------------------------------------------------------------------
        ekrans.fill(KRASA_FONS)
        for zx, zy, zr in zvaigznes:
            pygame.draw.circle(ekrans, (150, 155, 200), (zx, zy), zr)

        pygame.draw.circle(ekrans, KRASA_ORBITA, CENTRS, R_MIN, 1)
        pygame.draw.circle(ekrans, KRASA_ORBITA, CENTRS, R_MAX, 1)
        pygame.draw.circle(ekrans, (255, 190, 120), CENTRS, PLANETAS_RADIUSS + 6, 2)
        pygame.draw.circle(ekrans, KRASA_PLANETA, CENTRS, PLANETAS_RADIUSS)

        # kristāls 
        mx, my = s["moneta"]
        p = 9 + 2 * math.sin(s["laiks"] * 6)
        pygame.draw.polygon(ekrans, KRASA_MONETA,
                            [(mx, my - p), (mx + p * 0.7, my), (mx, my + p), (mx - p * 0.7, my)])

        # šķērslis
        pygame.draw.rect(ekrans, KRASA_SKERSLIS, s["skerslis"])
        pygame.draw.rect(ekrans, (255, 170, 170), s["skerslis"], 2)

        # pavadonis ar asti
        for i, (tx, ty) in enumerate(s["traila"]):
            r = 2 + i // 5
            pygame.draw.circle(ekrans, (30, 90 + i * 5, 110 + i * 6), (int(tx), int(ty)), r)
        sx = CENTRS[0] + s["radiuss"] * math.cos(s["lenkis"])
        sy = CENTRS[1] + s["radiuss"] * math.sin(s["lenkis"])
        krasa = (255, 120, 120) if s["zibsnis"] > 0 else KRASA_SPELETAJS
        pygame.draw.circle(ekrans, krasa, (int(sx), int(sy)), 11)
        pygame.draw.circle(ekrans, (255, 255, 255), (int(sx), int(sy)), 11, 2)

        # ------------------------------------------------------------------
        # 4. UZDEVUMS - Lietotāja norāde (UX) + punkti
        # ------------------------------------------------------------------
        punkti_teksts = fonts.render(f"Kristāli: {s['punkti']} / {MERKIS}", True, KRASA_MONETA)
        ekrans.blit(punkti_teksts, (16, 12))

        norade = mazais_fonts.render(
            "Vadība: A/D orbīta | W/S rādiuss | Mērķis: 10 p. | R - restarts",
            True, (200, 200, 215))
        ekrans.blit(norade, (PLATUMS // 2 - norade.get_width() // 2, AUGSTUMS - 26))

        # 2. uzdevums - uzvaras uzraksts
        if s["uzvara"]:
            tumsums = pygame.Surface((PLATUMS, AUGSTUMS), pygame.SRCALPHA)
            tumsums.fill((0, 0, 0, 150))
            ekrans.blit(tumsums, (0, 0))
            uzvara = liels_fonts.render("TU UZVARĒJI!", True, (255, 215, 0))
            ekrans.blit(uzvara, (PLATUMS // 2 - uzvara.get_width() // 2,
                                 AUGSTUMS // 2 - 60))
            vel = fonts.render("Spied R, lai spēlētu vēlreiz", True, KRASA_TEKSTS)
            ekrans.blit(vel, (PLATUMS // 2 - vel.get_width() // 2, AUGSTUMS // 2 + 20))

        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()
