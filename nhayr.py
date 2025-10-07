import pygame, random
pygame.init()

# ------------------- CÀI ĐẶT CƠ BẢN -------------------
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("VỊT NẢY")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 30)
sound_hit = pygame.mixer.Sound("am.mp3")

# ------------------- TẢI HÌNH ẢNH -------------------
BACKGROUND = pygame.transform.scale(pygame.image.load("trời.png"), (WIDTH, HEIGHT))
vit = pygame.transform.scale(pygame.image.load("vit.png"), (100, 90))
nen_thua = pygame.transform.scale(pygame.image.load("thua.png"), (WIDTH // 2, HEIGHT // 2))

def hinh_cot(y):
    cot = pygame.transform.scale(pygame.image.load("cot.png"), (50, y))
    return cot

# ------------------- LỚP NHÂN VẬT -------------------
class nhan_vat:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.trong_luc = 0.4
        self.toc_do = 0

    def nhảy(self):
        self.toc_do = -6
        

    def update(self):
        self.toc_do += self.trong_luc
        self.y += self.toc_do
        if self.y > HEIGHT - 60:
            self.y = HEIGHT - 60
            self.toc_do = 0
        elif self.y <= 0:
            self.y = 0

    def ve(self):
        screen.blit(vit, (self.x, self.y))

# ------------------- LỚP CỘT -------------------
class ccot:
    def __init__(self):
        self.x = WIDTH
        khoang = random.randint(120, 150)
        self.tren = random.randint(khoang, 400)
        self.duoi = 500 - (self.tren + khoang)
        if self.duoi < 50:
            self.duoi = 50

    def update(self):
        self.x -= 5

    def ve(self):
        screen.blit(hinh_cot(self.tren), (self.x, 0))
        screen.blit(hinh_cot(self.duoi), (self.x, 600 - self.duoi))

# ------------------- HÀM XỬ LÝ GAME -------------------
def kiem_tra_va_cham():
    viet_rect = pygame.Rect(viet_a.x, viet_a.y, 100, 90)
    for i in a[:]:
        i_rect_tren = pygame.Rect(i.x, 0, 50, i.tren)
        i_rect_duoi = pygame.Rect(i.x, 600 - i.duoi, 50, i.duoi)
        if viet_rect.colliderect(i_rect_duoi) or viet_rect.colliderect(i_rect_tren):
            return False
    return True

dem = 0
diem_ky_luc = 0

def ky_luc():
    global diem_ky_luc
    if diem_ky_luc <= dem:
        diem_ky_luc = dem

def tinh_diem():
    global dem
    for i in a[:]:
        if not hasattr(i, "da_qua"):
            i.da_qua = False
        if not i.da_qua and viet_a.x > i.x + 50:
            dem += 1
            i.da_qua = True

def hien_dem(x, y):
    tinh_diem()
    chu_dem = font.render(f"Diem: {dem}", True, (200, 0, 0))
    screen.blit(chu_dem, (x, y))

# ------------------- HÀM MAIN -------------------
def main():
    global dem
    running = True
    temp = True 

    while running:
        clock.tick(60)

        # --- Sự kiện ---
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if temp:
                if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE or event.type == pygame.MOUSEBUTTONDOWN:
                    viet_a.nhảy()
                    sound_hit.play()
            else:
                if event.type == pygame.MOUSEBUTTONDOWN:
                    x, y = pygame.mouse.get_pos()
                    if 200 <= x <= 250 and 400 <= y <= 450:
                        
                        reset_game()
                        temp = True

        # --- Vẽ nền ---
        screen.blit(BACKGROUND, (0, 0))

        # --- Khi đang chơi ---
        if temp:
            for cot in a[:]:
                cot.update()

            if len(a) == 0 or a[-1].x <= WIDTH - 200:
                a.append(ccot())

            for cot in a[:]:
                if cot.x < -60:
                    a.remove(cot)

            viet_a.update()
            viet_a.ve()

            if not kiem_tra_va_cham() or viet_a.y == HEIGHT - 60:
                temp = False

            for i in a[:]:
                i.ve()

            hien_dem(10, 10)

        # --- Khi thua ---
        else:
            screen.blit(nen_thua, (200, 120))
            hien_dem(350, 400)
            ky_luc()

            diem_kyluc = font.render(f"Diem Ky Luc: {diem_ky_luc}", True, (200, 0, 0))
            choi_lai = font.render("Choi lai", True, (200, 0, 0))
            screen.blit(choi_lai, (200, 400))
            screen.blit(diem_kyluc, (500, 400))

        pygame.display.flip()

    pygame.quit()

# ------------------- RESET GAME -------------------
def reset_game():
    global viet_a, a, dem
    viet_a = nhan_vat(100, 300)
    a = [ccot()]
    dem = 0

# ------------------- CHẠY GAME -------------------
reset_game()
main()
