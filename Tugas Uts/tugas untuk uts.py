import pygame
import random
import sys
import os

try:
    ASSET_DIR = os.path.dirname(os.path.abspath(__file__))
except NameError:
    ASSET_DIR = os.getcwd()

def cari_file_asli(folder, nama_file_dicari):
    """Fungsi ini akan mencari file yang paling mirip jika nama persisnya tidak ditemukan"""
    nama_dasar = os.path.splitext(nama_file_dicari)[0].lower()
    if os.path.exists(folder):
        for file_di_folder in os.listdir(folder):
            if nama_dasar in file_di_folder.lower():
                return os.path.join(folder, file_di_folder)
    return os.path.join(folder, nama_file_dicari)

FILES = {
    "PLAYER_IMG": cari_file_asli(ASSET_DIR, "player.png"),
    "ENEMY_IMG": cari_file_asli(ASSET_DIR, "alien.jpg"),  
    "SND_LASER": cari_file_asli(ASSET_DIR, "suara tembakan.mp3"),
    "SND_GAMEOVER": cari_file_asli(ASSET_DIR, "sound game over.mp3"),
    "BGM_GAMEPLAY": cari_file_asli(ASSET_DIR, "suara background.mp3")
}

MUSIC_VOLUME = 0.4
SFX_VOLUME = 0.6
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED   = (255, 50, 50)
CYAN  = (0, 200, 255)

class GameBase:
    def __init__(self):
        pygame.init()
        pygame.mixer.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Galactic Vanguard: Tugas UTS")
        self.clock = pygame.time.Clock()

    def draw_text(self, text, size, color, x, y, center=True):
        font = pygame.font.SysFont("Segoe UI", size, bold=True)
        surface = font.render(text, True, color)
        rect = surface.get_rect()
        if center: rect.center = (x, y)
        else: rect.topleft = (x, y)
        self.screen.blit(surface, rect)

class Star(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((random.randint(1, 2), random.randint(1, 2)))
        self.image.fill(WHITE)
        self.rect = self.image.get_rect()
        self.rect.x = random.randrange(SCREEN_WIDTH)
        self.rect.y = random.randrange(SCREEN_HEIGHT)
        self.speed = random.uniform(1.0, 5.0)

    def update(self):
        self.rect.y += self.speed
        if self.rect.y > SCREEN_HEIGHT:
            self.rect.y = -5
            self.rect.x = random.randrange(SCREEN_WIDTH)

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        try:
            orig_image = pygame.image.load(FILES["PLAYER_IMG"]).convert_alpha()
            self.image = pygame.transform.rotate(pygame.transform.scale(orig_image, (90, 90)), 270)
        except Exception as e:
            print(f"GAMBAR PLAYER GAGAL DIMUAT: {e} -> Coba cek file: {FILES['PLAYER_IMG']}") 
            self.image = pygame.Surface((45, 45))
            self.image.fill(CYAN)
        
        self.rect = self.image.get_rect()
        self.rect.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT - 100)
        self.speed = 7
        self.invincible = False
        self.invincibility_timer = 0

    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_a] and self.rect.left > 0: self.rect.x -= self.speed
        if keys[pygame.K_d] and self.rect.right < SCREEN_WIDTH: self.rect.x += self.speed
        if keys[pygame.K_w] and self.rect.top > 0: self.rect.y -= self.speed
        if keys[pygame.K_s] and self.rect.bottom < SCREEN_HEIGHT: self.rect.y += self.speed
        
        if self.invincible:
            self.invincibility_timer -= 1
            if self.invincibility_timer <= 0:
                self.invincible = False
                self.image.set_alpha(255)

    def trigger_hit(self):
        self.invincible = True
        self.invincibility_timer = 90
        self.image.set_alpha(150)

class Bullet(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((4, 12))
        self.image.fill((255, 255, 0))
        self.rect = self.image.get_rect(centerx=x, bottom=y)

    def update(self):
        self.rect.y -= 14
        if self.rect.bottom < 0: self.kill()

class Enemy(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        try:
            orig_image = pygame.image.load(FILES["ENEMY_IMG"]).convert_alpha()
            self.image = pygame.transform.rotate(pygame.transform.scale(orig_image, (60, 50)), 180)
        except Exception as e:
            print(f"GAMBAR MUSUH GAGAL DIMUAT: {e} -> Coba cek file: {FILES['ENEMY_IMG']}")
            self.image = pygame.Surface((40, 40))
            self.image.fill(RED)
        self.rect = self.image.get_rect()
        self.reset_position()

    def reset_position(self):
        self.rect.x = random.randint(50, SCREEN_WIDTH - 50)
        self.rect.y = random.randint(-800, -100)
        self.speed = random.randint(2, 6)

    def update(self):
        self.rect.y += self.speed
        if self.rect.top > SCREEN_HEIGHT:
            self.reset_position()

class Explosion(pygame.sprite.Sprite):
    def __init__(self, center):
        super().__init__()
        self.frames = []
        for i in range(1, 6):
            dummy = pygame.Surface((80, 80), pygame.SRCALPHA)
            pygame.draw.circle(dummy, (255, 100, 0), (40, 40), 8 * i)
            self.frames.append(dummy)
        self.index = 0
        self.image = self.frames[0]
        self.rect = self.image.get_rect(center=center)
        self.counter = 0

    def update(self):
        self.counter += 1
        if self.counter >= 4:
            self.counter = 0
            self.index += 1
            if self.index < len(self.frames): self.image = self.frames[self.index]
            else: self.kill()

class Engine(GameBase):
    def __init__(self):
        super().__init__()
        self.load_assets()
        
    def load_assets(self):
        try:
            self.snd_laser = pygame.mixer.Sound(FILES["SND_LASER"])
            self.snd_laser.set_volume(SFX_VOLUME)
        except Exception as e:
            print(f"SUARA TEMBAKAN GAGAL DIMUAT: {e}")
            self.snd_laser = None
            
        try:
            self.snd_gameover = pygame.mixer.Sound(FILES["SND_GAMEOVER"])
            self.snd_gameover.set_volume(SFX_VOLUME)
        except Exception as e:
            print(f"SUARA GAMEOVER GAGAL DIMUAT: {e}")
            self.snd_gameover = None

    def start_bgm(self):
        try:
            pygame.mixer.music.load(FILES["BGM_GAMEPLAY"])
            pygame.mixer.music.set_volume(MUSIC_VOLUME)
            pygame.mixer.music.play(-1)
        except Exception as e:
            print(f"MUSIK BACKGROUND GAGAL DIMUAT: {e}")

    def create_world(self):
        self.all_sprites = pygame.sprite.Group()
        self.enemies = pygame.sprite.Group()
        self.bullets = pygame.sprite.Group()
        
        for _ in range(40): self.all_sprites.add(Star())
            
        self.player = Player()
        self.all_sprites.add(self.player)
        
        for _ in range(10):
            en = Enemy()
            self.all_sprites.add(en)
            self.enemies.add(en)
            
        self.score = 0
        self.lives = 3

    def pause_menu(self):
        """Fungsi menangani Pause/Jeda"""
        pygame.mixer.music.pause() 
        paused = True
        
        while paused:
            self.clock.tick(FPS)
            
            overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
            overlay.set_alpha(10) 
            overlay.fill(BLACK)
            self.screen.blit(overlay, (0,0))
            
            self.draw_text("PAUSED", 64, CYAN, SCREEN_WIDTH//2, SCREEN_HEIGHT//2 - 50)
            self.draw_text("Press [P] or [ESC] to Resume", 24, WHITE, SCREEN_WIDTH//2, SCREEN_HEIGHT//2 + 20)
            self.draw_text("Press [Q] to Quit to Main Menu", 24, RED, SCREEN_WIDTH//2, SCREEN_HEIGHT//2 + 60)
            pygame.display.flip()
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT: 
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_p or event.key == pygame.K_ESCAPE:
                        paused = False 
                    if event.key == pygame.K_q:
                        return "QUIT" 
                        
        pygame.mixer.music.unpause() 
        return "RESUME"

    def game_over_screen(self):
        if self.snd_gameover:
            self.snd_gameover.play()
            
        waiting = True
        while waiting:
            self.clock.tick(FPS)
            self.screen.fill(BLACK)
            
            self.draw_text("GAME OVER", 64, RED, SCREEN_WIDTH//2, SCREEN_HEIGHT//2 - 50)
            self.draw_text(f"FINAL SCORE: {self.score}", 32, WHITE, SCREEN_WIDTH//2, SCREEN_HEIGHT//2 + 10)
            self.draw_text("Press [ENTER] to return to Menu", 24, CYAN, SCREEN_WIDTH//2, SCREEN_HEIGHT//2 + 70)
            
            pygame.display.flip()
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT: 
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
                    waiting = False

    def menu_loop(self):
        while True:
            self.screen.fill(BLACK)
            self.draw_text("GALACTIC VANGUARD", 50, CYAN, SCREEN_WIDTH//2, SCREEN_HEIGHT//2 - 40)
            self.draw_text("Press [ENTER] to Start", 26, WHITE, SCREEN_WIDTH//2, SCREEN_HEIGHT//2 + 40)
            pygame.display.flip()
            for event in pygame.event.get():
                if event.type == pygame.QUIT: pygame.quit(); sys.exit()
                if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
                    self.main_loop()

    def main_loop(self):
        self.create_world()
        self.start_bgm()
        running = True
        
        while running:
            self.clock.tick(FPS)
            self.screen.fill(BLACK)
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT: pygame.quit(); sys.exit()
                
                if event.type == pygame.KEYDOWN and (event.key == pygame.K_p or event.key == pygame.K_ESCAPE):
                    action = self.pause_menu()
                    if action == "QUIT":
                        running = False
                        break
                
                if (event.type == pygame.MOUSEBUTTONDOWN and event.button == 1) or \
                   (event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE):
                    bullet = Bullet(self.player.rect.centerx, self.player.rect.top)
                    self.all_sprites.add(bullet)
                    self.bullets.add(bullet)
                    if self.snd_laser: self.snd_laser.play()

            if not running:
                break 

            self.all_sprites.update()

            hits = pygame.sprite.groupcollide(self.enemies, self.bullets, False, True)
            for hit in hits:
                self.score += 20
                self.all_sprites.add(Explosion(hit.rect.center))
                hit.reset_position()

            if not self.player.invincible:
                if pygame.sprite.spritecollide(self.player, self.enemies, False):
                    self.lives -= 1
                    self.player.trigger_hit()
                    if self.lives <= 0: running = False

            self.all_sprites.draw(self.screen)
            self.draw_text(f"SCORE: {self.score}", 24, WHITE, 20, 20, center=False)
            self.draw_text(f"LIVES: {self.lives}", 24, RED, 20, 50, center=False)
            
            pause_surface = pygame.font.SysFont("Segoe UI", 18, bold=True).render("[P] Pause", True, CYAN)
            self.screen.blit(pause_surface, (SCREEN_WIDTH - 90, 20))
            
            pygame.display.flip()
        
        pygame.mixer.music.stop()
        if self.lives <= 0:
            self.game_over_screen()  
        
        self.menu_loop()         

if __name__ == "__main__":
    game = Engine()
    game.menu_loop()