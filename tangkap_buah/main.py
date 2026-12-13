import os
import random
import pygame

os.chdir(os.path.dirname(os.path.abspath(__file__)))
pygame.mixer.pre_init(22050, -16, 1, 512)
pygame.init()
layar = pygame.display.set_mode((600, 500))
pygame.display.set_caption("Tangkap Buah")
jam = pygame.time.Clock()
font = pygame.font.Font(None, 36)
font_besar = pygame.font.Font(None, 72)

suara = {n: pygame.mixer.Sound(f"sounds/{n}.wav") for n in ("tangkap", "bom", "kalah")}
pygame.mixer.music.load("sounds/musik.wav")
pygame.mixer.music.set_volume(0.4)
pygame.mixer.music.play(-1)

keranjang = pygame.Rect(250, 440, 100, 30)
WARNA = {"apel": (220, 50, 50), "jeruk": (250, 150, 30),
         "anggur": (130, 70, 170), "bom": (30, 30, 30)}


def benda_baru():
    jenis = random.choice(["apel", "jeruk", "anggur", "bom"])
    return jenis, pygame.Rect(random.randint(0, 570), -30, 30, 30)


def tulis(teks, y, f=font):
    gambar = f.render(teks, True, (30, 30, 60))
    layar.blit(gambar, gambar.get_rect(center=(300, y)))


status, skor, nyawa, tertinggi = "menu", 0, 3, 0
jenis, benda = benda_baru()

jalan = True
while jalan:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            jalan = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE and status != "main":
            status, skor, nyawa = "main", 0, 3
            jenis, benda = benda_baru()

    if status == "main":
        tombol = pygame.key.get_pressed()
        keranjang.x += (tombol[pygame.K_RIGHT] - tombol[pygame.K_LEFT]) * 7
        keranjang.clamp_ip(layar.get_rect())
        benda.y += min(4 + skor // 5, 10)

        if keranjang.colliderect(benda):
            if jenis == "bom":
                nyawa -= 1
                suara["bom"].play()
            else:
                skor += 1
                suara["tangkap"].play()
            jenis, benda = benda_baru()
        elif benda.top > 500:
            if jenis != "bom":  # buah lolos, nyawa berkurang
                nyawa -= 1
            jenis, benda = benda_baru()

        if nyawa <= 0:
            status, tertinggi = "kalah", max(tertinggi, skor)
            suara["kalah"].play()

    layar.fill((180, 225, 255))
    pygame.draw.rect(layar, (90, 170, 80), (0, 470, 600, 30))
    pygame.draw.rect(layar, (150, 90, 40), keranjang, border_radius=8)
    if status == "main":
        pygame.draw.circle(layar, WARNA[jenis], benda.center, 15)
        if jenis == "bom":
            pygame.draw.line(layar, (250, 120, 0), (benda.centerx, benda.top),
                             (benda.centerx + 8, benda.top - 10), 4)
        else:
            pygame.draw.ellipse(layar, (50, 140, 50), (benda.centerx, benda.top - 6, 14, 8))

    tulis(f"Skor: {skor}   Nyawa: {nyawa}   Tertinggi: {tertinggi}", 25)
    if status == "menu":
        tulis("TANGKAP BUAH", 180, font_besar)
        tulis("Tekan SPASI untuk mulai", 240)
        tulis("Panah kiri/kanan untuk bergerak", 280)
    elif status == "kalah":
        tulis("GAME OVER", 180, font_besar)
        tulis("Tekan SPASI untuk main lagi", 240)

    pygame.display.flip()
    jam.tick(60)

pygame.quit()
