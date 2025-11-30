import pygame
import time
import random

pygame.init()

# Layout
warna_putih = (255, 255, 255)
warna_hijau = (0, 255, 0)
warna_hitam = (0, 0, 0)
warna_merah = (213, 50, 80)
warna_oranye = (255, 140, 0)
warna_biru = (50, 153, 213)

lebar_layar = 600
tinggi_layar = 400

layar = pygame.display.set_mode((lebar_layar, tinggi_layar))
pygame.display.set_caption('Snake Game')

# Speed of snake
kecepatan_snake = 15
ukuran_block = 10
font_style = pygame.font.SysFont("bahnschrift", 25)
score_font = pygame.font.SysFont("comicsansms", 35)

# Fungsi untuk menampilkan skor
def nilai(skor):
    nilai_text = score_font.render("Skor: " + str(skor), True, warna_hitam)
    layar.blit(nilai_text, [0, 0])

# Fungsi untuk menampilkan pesan
def pesan(msg, warna):
    pesan_text = font_style.render(msg, True, warna)
    layar.blit(pesan_text, [lebar_layar / 6, tinggi_layar / 3])

# Fungsi utama untuk game
def gameLoop():
    game_over = False
    game_berjalan = True

    x1 = lebar_layar / 2
    y1 = tinggi_layar / 2

    x1_perubahan = 0
    y1_perubahan = 0

    panjang_snake = 1
    list_snake = []

    makananx = round(random.randrange(0, lebar_layar - ukuran_block) / 10.0) * 10.0
    makanany = round(random.randrange(0, tinggi_layar - ukuran_block) / 10.0) * 10.0

    clock = pygame.time.Clock()
    
    while game_berjalan:
        while game_over:
            layar.fill(warna_biru)
            pesan("Game Over! C = Replay Q = Exit", warna_merah)
            nilai(panjang_snake - 1)
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        game_berjalan = False
                        game_over = False
                    if event.key == pygame.K_c:
                        gameLoop()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_berjalan = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    x1_perubahan = -ukuran_block
                    y1_perubahan = 0
                elif event.key == pygame.K_RIGHT:
                    x1_perubahan = ukuran_block
                    y1_perubahan = 0
                elif event.key == pygame.K_UP:
                    y1_perubahan = -ukuran_block
                    x1_perubahan = 0
                elif event.key == pygame.K_DOWN:
                    y1_perubahan = ukuran_block
                    x1_perubahan = 0

        if x1 >= lebar_layar or x1 < 0 or y1 >= tinggi_layar or y1 < 0:
            game_over = True
        x1 += x1_perubahan
        y1 += y1_perubahan
        layar.fill(warna_biru)
        pygame.draw.rect(layar, warna_hijau, [makananx, makanany, ukuran_block, ukuran_block])
        list_snake.append([x1, y1])
        if len(list_snake) > panjang_snake:
            del list_snake[0]

        for x in list_snake[:-1]:
            if x == [x1, y1]:
                game_over = True

        for block in list_snake:
            pygame.draw.rect(layar, warna_hitam, [block[0], block[1], ukuran_block, ukuran_block])

        nilai(panjang_snake - 1)

        pygame.display.update()

        # Makanan
        if x1 == makananx and y1 == makanany:
            makananx = round(random.randrange(0, lebar_layar - ukuran_block) / 10.0) * 10.0
            makanany = round(random.randrange(0, tinggi_layar - ukuran_block) / 10.0) * 10.0
            panjang_snake += 1

        clock.tick(kecepatan_snake)

    pygame.quit()
    quit()

# Menjalankan game
gameLoop()
