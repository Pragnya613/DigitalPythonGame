import pygame, random, math

pygame.init()

#=======================================================================
#                            CONSTANTS
#=======================================================================

TILE_SIZE = 20
WIDTH     = 50 * TILE_SIZE
HEIGHT    = 30 * TILE_SIZE
FPS = 60
font = pygame.font.SysFont(None, 48)

PLAYER_WIDTH = 15
PLAYER_HEIGHT = 15

#=======================================================================
#                       	     COLORS
#=======================================================================

WHITE      = (255, 255, 255)
LIGHT_BLUE = (204, 229, 255)
BLUE       = (102, 178, 255)
TURQUOISE  = (153, 255, 255)
NAVY_BLUE  = (0, 0, 128)
BLACK      = (0, 0, 0)
OCEAN      = (34, 141, 217)

GOLD       = (255, 210, 40)
SAND       = (255, 220, 183)
LIGHT_GRAY = (176, 169, 158)
GREEN      = (43, 84, 53)
CORAL      = (214, 120, 155)

#=======================================================================
#                          PLAYER CLASS
#=======================================================================
class Player(pygame.sprite.Sprite):
	def __init__(self, x, y):
		super().__init__()
		self.image = pygame.image.load("fish.jpg").convert_alpha()
		self.image = pygame.transform.scale(self.image, (TILE_SIZE, TILE_SIZE))
		self.rect = self.image.get_rect(topleft=(x, y))
		
		self.speed = 5
		self.health = 90
		self.max_health = 100
		self.lives = 3
		self.inventory_size = 3
		self.air_capacity = 90
		self.max_air_capacity = 100
		self.move = True
		self.invincible = False	
		self.invincible_until = 0
		self.iframe_duration = 1000
		self.shoot_delay = 500

#-----------------------------------------------------------------------
#  Here is the player's inventory which contains all of the items that 
# they'll use in the game. These items will be bought at the store using
#        the sand dollars that they collect in level one.
#-----------------------------------------------------------------------
		self.inventory = {
			"Sand Dollar"
			"Bones"
			"Gas Tank"
			"Wet Suit" 
			"Fins"
			"Sub Hull"
			"Propeller"
			"Radar"
			}
			
	def add_item(self, item):
		if len(self.inventory) < self.inventory_size:
			self.inventory.append(item)
		else:
			print("You have a full inventory!", item)
	def use_item(self, index):
		if 0 <= index < len(self.inventory):
			item = self.inventory[index]
			if item == "Gas Tank" and self.air_capacity < self.max_air_capacity:
				self.air_capacity = (self.max_air_capacity, self.air_capacity + 10)
				print("Used Gas Tank! Current Lung Capacity:", self.air_capacity)
				del self.inventory[index]
	
	def update(self, walls, left_wall, right_wall, top_wall, bottom_wall, rocks):

		keys = pygame.key.get_pressed()

		old_x, old_y = self.rect.topleft

		#Horizontal movement
		if keys[pygame.K_LEFT]:
			self.rect.x -= self.speed
		if keys[pygame.K_RIGHT]:
			self.rect.x += self.speed
			
		if pygame.sprite.spritecollide(self, walls, False):
			self.rect.x = old_x
			
		if pygame.sprite.spritecollide(self, rocks, False):
			self.rect.x = old_x
			
		#Vertical movement
		if keys[pygame.K_UP]:
			self.rect.y -= self.speed
		if keys[pygame.K_DOWN]:
			self.rect.y += self.speed
			
		if pygame.sprite.spritecollide(self, walls, False):
			self.rect.y = old_y
			
		if pygame.sprite.spritecollide(self, rocks, False):
			self.rect.y = old_y
			
		if self.invincible and pygame.time.get_ticks() >= self.invincible_until:
			self.invincible = False
			
	def takeDamage(self):
		now = pygame.time.get_ticks()
		if self.invincible and now < self.invincible_until:
			return
		self.invincible = False
		self.health -= 5
		self.invincible = True
		self.invincible_until = now + self.iframe_duration
	
	def shootDelay(self):
		now = pygame.time.get_ticks()
		if self.invincible and now < self.invincible_until:
			return
		self.invincible = False
		self.health -= 5
		self.invincible = True
		self.invincible_until = now + self.iframe_duration

	def inventory(self, inventory):
		# Checks if the inventory has been opened
		if keys[pygame.K_i]:
			show_inventory = not show_inventory
			pygame.time.wait(200)
		
		for i in range(1, 10):
			if keys[getattr(pygame, f"K_{i}")]:
				player.use_item(i-1)
				pygame.time.wait(200)
		if show_inventory:
			inv_text = font.render("Inventory:", True, BLACK)
			screen.blit(inv_text, (350, 10))
			for idx, item in enumerate(player.inventory):
				item_text = font.render(f"{idx+1}: {item}", True, BLACK)
				screen.blit(item_text, (350, 40 + idx*30))
				
		#Shows the player their health
		if keys[pygame.K_s]:
			text = font.render("Health: " + str(player.health) + "/" + str(player.max_health), True, WHITE)
			text = font.render("Air Capacity: " + str(player.air_capacity) + "/" + str(player.max_air_capacity), True, WHITE)
			text_rect = text.get_rect(center=(WIDTH // 2, HEIGHT // 2))
			
			background = text_rect.inflate(30, 20)
			pygame.draw.rect(screen, BLACK, background)
			screen.blit(text, text_rect)
			
#=======================================================================
#                           WALL CLASS
#=======================================================================

class Wall(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((TILE_SIZE, TILE_SIZE))
        self.image.fill(BLACK)
        self.rect = self.image.get_rect(topleft = (x,y))

#=======================================================================
#                            ROCK CLASS
#=======================================================================

class Rocks(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((TILE_SIZE, TILE_SIZE))
        self.image.fill(LIGHT_GRAY)
        self.rect = self.image.get_rect(topleft = (x,y))
        
#=======================================================================
#                          TOP SPAWN CLASS
#=======================================================================

class TopSpawn(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((TILE_SIZE, TILE_SIZE))
        self.image.fill(BLACK)
        self.rect = self.image.get_rect(topleft = (x,y))
        
#=======================================================================
#                        LEFT SPAWN CLASS
#=======================================================================

class LeftSpawn(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((TILE_SIZE, TILE_SIZE))
        self.image.fill(BLACK)
        self.rect = self.image.get_rect(topleft = (x,y))

#=======================================================================
#                         RIGHT SPAWN CLASS
#=======================================================================

class RightSpawn(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((TILE_SIZE, TILE_SIZE))
        self.image.fill(BLACK)
        self.rect = self.image.get_rect(topleft = (x,y))
        
#=======================================================================
#                         BOTTOM SPAWN CLASS
#=======================================================================

class BottomSpawn(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((TILE_SIZE, TILE_SIZE))
        self.image.fill(BLACK)
        self.rect = self.image.get_rect(topleft = (x,y))

#=======================================================================
#                       LEFT WALL CLASS
#=======================================================================

class LeftWall(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((TILE_SIZE, TILE_SIZE))
        self.image.fill(BLACK)
        self.rect = self.image.get_rect(topleft = (x,y))
        
#=======================================================================
#                          RIGHT WALL CLASS
#=======================================================================

class RightWall(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((TILE_SIZE, TILE_SIZE))
        self.image.fill(BLACK)
        self.rect = self.image.get_rect(topleft = (x,y))
        
#=======================================================================
#                          TOP WALL CLASS
#=======================================================================

class TopWall(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((TILE_SIZE, TILE_SIZE))
        self.image.fill(BLACK)
        self.rect = self.image.get_rect(topleft = (x,y))

#=======================================================================
#                         BOTTOM WALL CLASS
#=======================================================================

class BottomWall(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((TILE_SIZE, TILE_SIZE))
        self.image.fill(BLACK)
        self.rect = self.image.get_rect(topleft = (x,y))

#=======================================================================
#                          STORE WALL CLASS
#=======================================================================

class StoreWall(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((TILE_SIZE, TILE_SIZE))
        self.image.fill(BLACK)
        self.rect = self.image.get_rect(topleft = (x,y))

#=======================================================================
#                            LAND CLASS
#=======================================================================

class Land(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((TILE_SIZE, TILE_SIZE))
        self.image.fill(SAND)
        self.rect = self.image.get_rect(topleft = (x,y))

#=======================================================================
#                            LAVA CLASS
#=======================================================================

class Lava(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((TILE_SIZE, TILE_SIZE))
        self.image.fill(GOLD)
        self.rect = self.image.get_rect(topleft = (x,y))

#=======================================================================
#                        SAND DOLLAR CLASS
#=======================================================================

class SandDollar(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.image.load("sandDollar.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (TILE_SIZE, TILE_SIZE))
        self.rect = self.image.get_rect(topleft = (x,y))
        
#=======================================================================
#                           BONE CLASS
#=======================================================================

class Bone(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((TILE_SIZE, TILE_SIZE))
        self.image.fill(LIGHT_GRAY)
        self.rect = self.image.get_rect(topleft = (x,y))
        
#=======================================================================
#                          CORAL CLASS
#=======================================================================

class Coral(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((TILE_SIZE, TILE_SIZE))
        self.image.fill(CORAL)
        self.rect = self.image.get_rect(topleft = (x,y))
        
#=======================================================================
#                        SEAWEED CLASS
#=======================================================================

class Kelp(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((TILE_SIZE, TILE_SIZE))
        self.image.fill(GREEN)
        self.rect = self.image.get_rect(topleft = (x,y))
        
#=======================================================================
#                          WATER CLASS
#=======================================================================

class Water(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((TILE_SIZE, TILE_SIZE))
        self.image.fill(OCEAN)
        self.rect = self.image.get_rect(topleft = (x,y))
        
#=======================================================================
#                        HELPFUl NPC CLASS
#=======================================================================

class HelpfulNPC(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.image.load("clownfish.png")
        self.image = pygame.transform.scale(self.image, (TILE_SIZE, TILE_SIZE))  # Resize to fit tile
        self.rect = self.image.get_rect(topleft = (x,y))

dialog_active = False
dialog_index = 0
dialog_lines = [
		"Clownfish: Hello there!",
		"Player: Hi!",
		"Clownfish: What are you looking for?",
		"Player: I need more tools to dive deeper into the ocean. Could you help me find those?",
		"Clownfish: Of Course!",
		"Clownfish: In order to get better equipment, go to the store to buy or upgrade your supplies!",
		"Player: Wait, but how would I pay to get better technology?",
		"Clownfish: Did you notice the sand dollars when you arrived here?",
		"Player: Yes . . . ?",
		"Clownfish: Collect those sand dollars in order to be able to buy more things and upgrade your abilities!",
		"Clownfish: Also, you can open and close your inventory by pressing the letter 'i' and you can check your health, hunger, and air capacity by pressing 's'",
		"Player: Wow! Thanks for all your help!",
		"Clownfish: Wait! Before you leave, here's 5 sand dollars to help you get started and good luck!",
		"Player: Thank you!"
		]
#=======================================================================
#                         TREASURE CLASS
#=======================================================================

class Treasure(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.image.load("treasure.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (TILE_SIZE, TILE_SIZE))
        self.rect = self.image.get_rect(topleft = (x,y))
        
#=======================================================================
#                            KEY CLASS
#=======================================================================

class Key(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.image.load("key.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (TILE_SIZE, TILE_SIZE))
        self.rect = self.image.get_rect(topleft = (x,y))
        
#=======================================================================
#                          GAS TANK CLASS
#=======================================================================

class GasTank(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.image.load("airTank.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (TILE_SIZE, TILE_SIZE))
        self.rect = self.image.get_rect(topleft = (x,y))
        
#=======================================================================
#                          WET SUIT CLASS
#=======================================================================

class WetSuit(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.image.load("wetsuit.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (TILE_SIZE, TILE_SIZE))
        self.rect = self.image.get_rect(topleft = (x,y))
        
#=======================================================================
#                            FIN CLASS
#=======================================================================

class Fins(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((TILE_SIZE, TILE_SIZE))
        self.image.fill(CORAL)
        self.rect = self.image.get_rect(topleft = (x,y))
        
#=======================================================================
#                          SUB HULL CLASS
#=======================================================================

class SubHull(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.image.load("subhull.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (TILE_SIZE, TILE_SIZE))
        self.rect = self.image.get_rect(topleft = (x,y))

#=======================================================================
#                           PROPELLER CLASS
#=======================================================================

class Propeller(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.image.load("propeller.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (TILE_SIZE, TILE_SIZE))
        self.rect = self.image.get_rect(topleft = (x,y))

#=======================================================================
#                           RADAR CLASS
#=======================================================================

class Radar(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.image.load("radar.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (TILE_SIZE, TILE_SIZE))
        self.rect = self.image.get_rect(topleft = (x,y))
        
#=======================================================================
#                           ENEMY CLASS
#=======================================================================

class Enemy(pygame.sprite.Sprite):
	def __init__(self, x, y):
		super().__init__()
		self.image = pygame.Surface((TILE_SIZE, TILE_SIZE))
		self.image.fill(BLUE)
		self.rect = self.image.get_rect(topleft = (x,y))
		self.health = 1

	def update(self, walls, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites):
		# Random movement
		old_x, old_y = self.rect.topleft
		if random.randint(0, 100) == 0:
			self.rect.x += random.choice([-TILE_SIZE, TILE_SIZE, 0])
			self.rect.y += random.choice([-TILE_SIZE, TILE_SIZE, 0])
		if pygame.sprite.spritecollide(self, walls, False):
			self.rect.x = old_x
			self.rect.y = old_y

#=======================================================================
#                           SHARK CLASS
#=======================================================================

class Shark(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.image.load("shark.png")
        self.image = pygame.transform.scale(self.image, (TILE_SIZE, TILE_SIZE))  # Resize to fit tile
        self.rect = self.image.get_rect(topleft = (x,y))
        
#=======================================================================
#                           SQUID CLASS
#=======================================================================

class Squid(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((TILE_SIZE, TILE_SIZE))
        self.image.fill(BLUE)
        self.rect = self.image.get_rect(topleft = (x,y))

#=======================================================================
#                           BOSS 1 CLASS
#=======================================================================

class BossOne(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((TILE_SIZE, TILE_SIZE))
        self.image.fill(BLUE)
        self.rect = self.image.get_rect(topleft = (x,y))
        
#=======================================================================
#                          BOSS 2 CLASS
#=======================================================================

class BossTwo(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((TILE_SIZE, TILE_SIZE))
        self.image.fill(BLUE)
        self.rect = self.image.get_rect(topleft = (x,y))
        
#=======================================================================
#                        START POINT CLASS
#=======================================================================

class StartPoint(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()

        self.image = pygame.Surface(
            (TILE_SIZE, TILE_SIZE)
        )
        self.image.fill(SAND)
        self.rect = self.image.get_rect(topleft=(x, y))
        
#=======================================================================
#                          HARPOON CLASS
#=======================================================================
class Harpoon(pygame.sprite.Sprite):
	def __init__(self, x, y, target_pos):
		super().__init__()
		self.image = pygame.image.load("harpoon.png").convert_alpha()
		self.image = pygame.transform.scale(self.image, (TILE_SIZE, TILE_SIZE))
		self.rect = self.image.get_rect(topleft=(x, y))
		dx, dy = target_pos[0] - x, target_pos[1] - y
		dist = max(1, (dx**2 + dy**2) ** 0.5)
		self.vx, self.vy = dx / dist * 8, dy / dist * 8
		angleRad = math.atan2(-dy, dx)
		angleDe = math.degrees(angleRad)
		self.image = pygame.transform.rotate(self.image, angleDe)
		
	def update(self):
		self.rect.x += self.vx
		self.rect.y += self.vy
		# Remove if off screen
		if not screen.get_rect().colliderect(self.rect):
			self.kill()
		print(self.rect.x, self.rect.y)
		
#=======================================================================
#                          AIR CLASS
#=======================================================================		
class Air(pygame.sprite.Sprite):
	def __init__(self, x, y):
		super().__init__()
		self.image = pygame.image.load("air.png").convert_alpha()
		self.image = pygame.transform.scale(self.image, (TILE_SIZE, TILE_SIZE))
		self.rect = self.image.get_rect(topleft=(x, y))
		self.image = pygame.Surface(
			(TILE_SIZE, TILE_SIZE)
		)
		
		
	def update(self):
		
		air = None
		x = col_index * TILE_SIZE
		y = row_index * TILE_SIZE
		if x == 20 and y == 20:
			air = Air(x,y)
			air_sprites.add(air)	
        
#=======================================================================
#                        LOADING THE GAME
#=======================================================================

bullets = pygame.sprite.Group()
shooting_sprites = pygame.sprite.Group()
air_sprites = pygame.sprite.Group()
player = None
def load_game(game, player, spawn_pt="P"):
	game_sprites = pygame.sprite.Group()
	all_sprites = pygame.sprite.LayeredUpdates()
	left_wall_sprites = pygame.sprite.Group()
	right_wall_sprites = pygame.sprite.Group()
	top_wall_sprites = pygame.sprite.Group()
	bottom_wall_sprites = pygame.sprite.Group()
	rocks_sprites = pygame.sprite.Group()
	wall_sprites = pygame.sprite.Group()

	store_wall_sprites = pygame.sprite.Group()
	land_sprites = pygame.sprite.Group()
	lava_sprites = pygame.sprite.Group()
	
	sand_dollar_sprites = pygame.sprite.Group()
	bone_sprites = pygame.sprite.Group()
	coral_sprites = pygame.sprite.Group()
	kelp_sprites = pygame.sprite.Group()
	water_sprites = pygame.sprite.Group()
	
	helpful_npc_sprites = pygame.sprite.Group()
	treasure_sprites = pygame.sprite.Group()
	key_sprites = pygame.sprite.Group()
	gas_tank_sprites = pygame.sprite.Group()
	wetsuit_sprites = pygame.sprite.Group()
	fins_sprites = pygame.sprite.Group()
	sub_hull_sprites = pygame.sprite.Group()
	propeller_sprites = pygame.sprite.Group()
	radar_sprites = pygame.sprite.Group()
	
	enemy_sprites = pygame.sprite.Group()
	start_point = None
	
	top_spawn = None
	right_spawn = None
	bottom_spawn = None
	left_spawn = None
	
	left_wall = None
	right_wall = None
	top_wall = None
	bottom_wall = None
	
	rocks = None
	land = None
	lava = None

	sand_dollar = None
	bone = None
	coral = None
	kelp = None
	water = None

	helpful_npc = None
	treasure = None
	key = None
	gas_tank = None
	wetsuit = None
	fins = None
	sub_hull = None
	propeller = None
	radar = None
	
	enemy = None
	shark = None
	squid = None
	boss_one = None
	boss_two = None
	
	with open (game, "r") as file:
		maze_level = [line.strip() for line in file]

	for row_index, row in enumerate(maze_level):
			for col_index, char in enumerate (row):
				x = col_index * TILE_SIZE
				y = row_index * TILE_SIZE
				
				# The structural aspects of the game
				if char == "1":
					wall = Wall(x,y)
					all_sprites.add(wall)
					wall_sprites.add(wall)
				elif char == spawn_pt:
					start_point = StartPoint(x,y)
					all_sprites.add(start_point)
					
					if player is None:
						player = Player(x, y)
					else:
						player.rect.topleft = (x, y)
					
					all_sprites.add(player, layer = 800)
				elif char == "S":
					rocks = Rocks(x, y)
					all_sprites.add(rocks)
					rocks_sprites.add(rocks)
					game_sprites.add(rocks_sprites)
				elif char == "t":
					top_spawn = TopSpawn(x, y)
					all_sprites.add(top_spawn)
				elif char == "l":
					left_spawn = LeftSpawn(x, y)
					all_sprites.add(left_spawn)
				elif char == "r":
					right_spawn = RightSpawn(x, y)
					all_sprites.add(right_spawn)
				elif char == "b":
					bottom_spawn = BottomSpawn(x, y)
					all_sprites.add(bottom_spawn)
					
				elif char == "L":
					left_wall = LeftWall(x, y)
					all_sprites.add(left_wall)
					left_wall_sprites.add(left_wall)
					game_sprites.add(left_wall_sprites)
				elif char == "R":
					right_wall = RightWall(x, y)
					all_sprites.add(right_wall)
					right_wall_sprites.add(right_wall)
					game_sprites.add(right_wall_sprites)
				elif char == "T":
					top_wall = TopWall(x, y)
					all_sprites.add(top_wall)
					top_wall_sprites.add(top_wall)
					game_sprites.add(top_wall_sprites)
				elif char == "B":
					bottom_wall = BottomWall(x, y)
					all_sprites.add(bottom_wall)
					bottom_wall_sprites.add(bottom_wall)
					game_sprites.add(bottom_wall_sprites)
		
				elif char == "Z":
					store_wall = StoreWall(x, y)
					all_sprites.add(store_wall)
					store_wall_sprites.add(store_wall)
					game_sprites.add(store_wall_sprites)
				elif char == "E":
					land = Land(x, y)
					all_sprites.add(land)
					land_sprites.add(land)
					game_sprites.add(land_sprites)
				elif char == "M":
					lava = Lava(x, y)
					all_sprites.add(lava)
					lava_sprites.add(lava)
					game_sprites.add(lava_sprites)
					
				# These are the collectable/decorative objects in the game
				elif char == "D":
					sand_dollar = SandDollar(x, y)
					all_sprites.add(sand_dollar)
					sand_dollar_sprites.add(sand_dollar)
					game_sprites.add(sand_dollar_sprites)
				elif char == "N":
					bone = Bone(x, y)
					all_sprites.add(bone)
					bone_sprites.add(bone)
					game_sprites.add(bone_sprites)
				elif char == "C":
					coral = Coral(x, y)
					all_sprites.add(coral)
					coral_sprites.add(coral)
					game_sprites.add(coral_sprites)
				elif char == "K":
					kelp = Kelp(x, y)
					all_sprites.add(kelp)
					kelp_sprites.add(kelp)
					game_sprites.add(kelp_sprites)
				elif char == "W":
					water = Water(x, y)
					all_sprites.add(water)
					water_sprites.add(water)
					game_sprites.add(water_sprites)

				#These are the interactive elements in the game
				elif char == "2":
					helpful_npc = HelpfulNPC(x, y)
					all_sprites.add(helpful_npc)
					helpful_npc_sprites.add(helpful_npc)
					game_sprites.add(helpful_npc_sprites)
				elif char == "X":
					treasure = Treasure(x, y)
					all_sprites.add(treasure)
					treasure_sprites.add(treasure)
					game_sprites.add(treasure_sprites)
				elif char == "J":
					key = Key(x, y)
					all_sprites.add(key)
					key_sprites.add(key)
					game_sprites.add(key_sprites)
				elif char == "G":
					gas_tank = GasTank(x, y)
					all_sprites.add(gas_tank)
					gas_tank_sprites.add(gas_tank)
					game_sprites.add(gas_tank_sprites)
				elif char == "Y":
					wetsuit = WetSuit(x, y)
					all_sprites.add(wetsuit)
					wetsuit_sprites.add(wetsuit)
					game_sprites.add(wetsuit_sprites)
				elif char == "F":
					fins = Fins(x, y)
					all_sprites.add(fins)
					fins_sprites.add(fins)
					game_sprites.add(fins_sprites)
				elif char == "H":
					sub_hull = SubHull(x, y)
					all_sprites.add(sub_hull)
					sub_hull_sprites.add(sub_hull)
					game_sprites.add(sub_hull_sprites)
				elif char == "O":
					propeller = Propeller(x, y)
					all_sprites.add(propeller)
					propeller_sprites.add(propeller)
					game_sprites.add(propeller_sprites)
				elif char == "A":
					radar = Radar(x, y)
					all_sprites.add(radar)
					radar_sprites.add(radar)
					game_sprites.add(radar_sprites)

				#These are the enemies/antagonists in the game
				elif char == "3":
					enemy = Enemy(x,y)
					all_sprites.add(enemy)
					enemy_sprites.add(enemy)
					all_sprites.add(enemy, layer = 801)
					land = Land(x, y)
					all_sprites.add(land)
					land_sprites.add(land)
				elif char == "I":
					shark = Shark(x, y)
					all_sprites.add(shark)
				elif char == "Q":
					squid = Squid(x, y)
					all_sprites.add(squid)
				elif char == "4":
					boss_one = BossOne(x, y)
					all_sprites.add(boss_one)
				elif char == "5":
					boss_two = BossTwo(x, y)
					all_sprites.add(boss_two)

	return all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two
	pass
	
npc = pygame.Rect(200, 150, 30, 30)

def main():
	screen = pygame.display.set_mode((WIDTH, HEIGHT))
	pygame.display.set_caption("Ocean Game")

	clock = pygame.time.Clock()
	zone = "19"
	level = "1"
	
	key = 0

	player = None

	all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "P")
	
	running = True
	game_won = False
	dialog_active = False
	
	while running:
		
		player.update(wall_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, rocks_sprites)
		enemy_sprites.update(wall_sprites, wall_sprites, wall_sprites, wall_sprites, wall_sprites)
		bullets.update
		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				running = False
				
			if event.type == pygame.MOUSEBUTTONDOWN:
				bullet = Harpoon(player.rect.centerx, player.rect.centery, pygame.mouse.get_pos())
				shooting_sprites.add(bullet)
				bullets.add(bullet)
				
			if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
				player.shoot(pygame.mouse.get_pos())
				
			if event.type == pygame.KEYDOWN:
				if event.key == pygame.K_r and game_won:
					player.rect.topleft = start_point.rect.topleft
					game_won = False
				keys = pygame.key.get_pressed()
				if player.move:
					if keys[pygame.K_LEFT]:
						player.rect.x -= 1
					if keys[pygame.K_RIGHT]:
						player.rect.x += 1
					if keys[pygame.K_UP]:
						player.rect.y -= 1
					if keys[pygame.K_DOWN]:
						player.rect.y += 1
						
#			if pygame.sprite.collide_rect(npc) and not dialog_active:
#				if keys[pygame.K_e]:
#					dialog_active = True
#					player.move = False
#					dialog_index = 0
					
			if dialog_active and keys[pygame.K_SPACE]:
				dialog_index += 1
				pygame.time.wait(200)  # Small delay to avoid skipping multiple lines

				if dialog_index >= len(dialog_lines):
					dialog_active = False
					move = True

					# Push player away so they don't immediately retrigger
					if player.colliderect(npc):
						player.y = npc.top - player.height - 10

			if not game_won:
				if  pygame.sprite.spritecollide(player, right_wall_sprites, False) and zone == "9":
					zone = "10"
					all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "P")
				elif pygame.sprite.spritecollide(player, bottom_wall_sprites, False) and zone == "9":
					zone = "10"
					all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "P")
				if pygame.sprite.spritecollide(player, right_wall_sprites, False) and zone == "18":
					zone = "19"
					all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "P")
				elif pygame.sprite.spritecollide(player, bottom_wall_sprites, False) and zone == "18":
					zone = "19"
					all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "P")

#=======================================================================
# 			This code below starts the dialogue for the npc
#=======================================================================

		# Drawing
		screen.fill(WHITE)
		pygame.draw.rect(screen, BLUE, player)
		
		if player.rect.bottom >= HEIGHT and zone == "1":
			zone = "4"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "t")
		elif player.rect.right >= WIDTH and zone == "1":
			zone = "2"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "l")
		elif player.rect.bottom >= HEIGHT and zone == "2":
			zone = "6"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "t")
		elif player.rect.right >= WIDTH and zone == "2":
			zone = "3"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "l")
		elif player.rect.left <= 10 and zone == "2":
			zone = "1"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "r")
		elif player.rect.left <= 10 and zone == "3":
			zone = "2"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "r")
		elif player.rect.bottom >= HEIGHT and zone == "3":
			zone = "6"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "t")
		elif player.rect.top <= 10 and zone == "4":
			zone = "1"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "b")
		elif player.rect.right >= WIDTH and zone == "4":
			zone = "5"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "l")
		elif player.rect.bottom >= HEIGHT and zone == "4":
			zone = "7"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "t")
		if player.rect.top <= 10 and zone == "5":
			zone = "2"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "b")
		elif player.rect.right >= WIDTH and zone == "5":
			zone = "6"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "l")
		elif player.rect.bottom >= HEIGHT and zone == "5":
			zone = "8"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "t")
		elif player.rect.left <= 10 and zone == "5":
			zone = "4"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "r")
		elif player.rect.top <= 10 and zone == "6":
			zone = "3"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "")
		elif player.rect.left <= 10 and zone == "6":
			zone = "5"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "r")
		elif player.rect.bottom >= HEIGHT and zone == "6":
			zone = "9"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "t")
		elif player.rect.right >= WIDTH and zone == "7":
			zone = "8"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "l")
		elif player.rect.top <= 10 and zone == "7":
			zone = "4"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "b")
		elif player.rect.top <= 10 and zone == "8":
			zone = "5"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "b")
		elif player.rect.left <= 10 and zone == "8":
			zone = "7"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "r")
		elif player.rect.right >= WIDTH and zone == "8":
			zone = "9"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "l")
		elif player.rect.left <= 10 and zone == "9":
			zone = "8"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "r")
		elif player.rect.top <= 10 and zone == "9":
			zone = "6"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "b")
		
#==========================================================================================================================================================================================================================================================		
		if player.rect.bottom >= HEIGHT and zone == "10":
			zone = "13"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "t")
		elif player.rect.right >= WIDTH and zone == "10":
			zone = "11"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "l")
		elif player.rect.bottom >= HEIGHT and zone == "11":
			zone = "15"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "t")
		elif player.rect.right >= WIDTH and zone == "11":
			zone = "12"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "l")
		elif player.rect.left <= 20 and zone == "11":
			zone = "10"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "r")
		elif player.rect.left <= 20 and zone == "12":
			zone = "11"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "r")
		elif player.rect.bottom >= HEIGHT and zone == "12":
			zone = "15"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "t")
		elif player.rect.top <= 20 and zone == "13":
			zone = "10"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "b")
		elif player.rect.right >= WIDTH and zone == "13":
			zone = "14"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "l")
		elif player.rect.bottom >= HEIGHT and zone == "13":
			zone = "16"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "t")
		if player.rect.top <= 20 and zone == "14":
			zone = "11"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "b")
		elif player.rect.right >= WIDTH and zone == "14":
			zone = "15"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "l")
		elif player.rect.bottom >= HEIGHT and zone == "14":
			zone = "17"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "t")
		elif player.rect.left <= 20 and zone == "14":
			zone = "13"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "r")
		elif player.rect.top <= 20 and zone == "15":
			zone = "12"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "")
		elif player.rect.left <= 20 and zone == "15":
			zone = "14"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "r")
		elif player.rect.bottom >= HEIGHT and zone == "15":
			zone = "18"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "t")
		elif player.rect.right >= WIDTH and zone == "16":
			zone = "17"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "l")
		elif player.rect.top <= 20 and zone == "16":
			zone = "13"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "b")
		elif player.rect.top <= 20 and zone == "17":
			zone = "14"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "b")
		elif player.rect.left <= 20 and zone == "17":
			zone = "16"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "r")
		elif player.rect.right >= WIDTH and zone == "17":
			zone = "18"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "l")
		elif player.rect.left <= 20 and zone == "18":
			zone = "17"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "r")
		elif player.rect.top <= 20 and zone == "18":
			zone = "15"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "b")
#==========================================================================================================================================================================================================================================================
		if player.rect.bottom >= HEIGHT and zone == "19":
			zone = "22"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "t")
		elif player.rect.right >= WIDTH and zone == "19":
			zone = "20"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "l")
		elif player.rect.bottom >= HEIGHT and zone == "20":
			zone = "24"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "t")
		elif player.rect.right >= WIDTH and zone == "20":
			zone = "21"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "l")
		elif player.rect.left <= 20 and zone == "20":
			zone = "19"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "r")
		elif player.rect.left <= 20 and zone == "21":
			zone = "20"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "r")
		elif player.rect.bottom >= HEIGHT and zone == "21":
			zone = "24"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "t")
		elif player.rect.top <= 20 and zone == "22":
			zone = "19"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "b")
		elif player.rect.right >= WIDTH and zone == "22":
			zone = "23"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "l")
		elif player.rect.bottom >= HEIGHT and zone == "22":
			zone = "25"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "t")
		if player.rect.top <= 20 and zone == "23":
			zone = "20"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "b")
		elif player.rect.right >= WIDTH and zone == "23":
			zone = "24"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "l")
		elif player.rect.bottom >= HEIGHT and zone == "23":
			zone = "26"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "t")
		elif player.rect.left <= 20 and zone == "23":
			zone = "22"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "r")
		elif player.rect.top <= 20 and zone == "24":
			zone = "21"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "")
		elif player.rect.left <= 20 and zone == "24":
			zone = "23"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "r")
		elif player.rect.bottom >= HEIGHT and zone == "24":
			zone = "27"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "t")
		elif player.rect.right >= WIDTH and zone == "25":
			zone = "26"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "l")
		elif player.rect.top <= 20 and zone == "25":
			zone = "22"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "b")
		elif player.rect.top <= 20 and zone == "26":
			zone = "23"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "b")
		elif player.rect.left <= 20 and zone == "26":
			zone = "25"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "r")
		elif player.rect.right >= WIDTH and zone == "26":
			zone = "27"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "l")
		elif player.rect.left <= 20 and zone == "27":
			zone = "26"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "r")
		elif player.rect.top <= 20 and zone == "27":
			zone = "24"
			all_sprites, wall_sprites, player, rocks_sprites, left_wall_sprites, right_wall_sprites, top_wall_sprites, bottom_wall_sprites, store_wall_sprites, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure_sprites, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, enemy_sprites, shark, squid, boss_one, boss_two = load_game("map" + zone + ".txt", player, spawn_pt = "b")

#		pygame.draw.rect(screen, GREEN, npc)
#		pygame.display.set_caption("Health: " + str(player.health) + "/" + str(player.max_health))
#		health_text = font.render(f"Health: {player.health}", True, BLACK)
#		screen.blit(health_text, (10, 10))

#		if pygame.sprite.collide_rect(player, helpful_npc) and dialog_active is False:
#			if keys[pygame.K_d]:
#				dialog_active = True
#				player.move = False
#				dialog_index = 0
				
#		if dialog_active and keys[pygame.K_SPACE]:
#			dialog_index += 1
#			pygame.time.wait(200)

#			if dialog_index >= len(dialog_lines):
#				dialog_active = False
#				player.move = True
#				# Give sand dollar to player at the end of the dialogue
#				player.add_item("Sand Dollar")
#				# Push the player away from the NPC
#				if player.rect.colliderect(npc):
#					player.rect.y = npc.top - player.rect.height - 15

		# Dialog
#		if dialog_active and player.dialog_index < len(dialog_lines):
#			text = font.render(dialog_lines[dialog_index], True, BLACK)
#			screen.blit(text, (50, 280))		

#=======================================================================
#				         Collecting Keys
#=======================================================================
					
#			if pygame.sprite.collide_rect(player, key_sprites):
#				key += 1

#=======================================================================
#				      Buying items from the Store
#=======================================================================
#				if pygame.sprite.collide_rect(player, store_wall_sprites):
				
				
#=======================================================================
#				     Upgrading items in the Store
#=======================================================================

#					if pygame.sprite.collide_rect(player, store_wall):

#						if keys[pygame.K_i]:
#							show_inventory = not show_inventory
#							pygame.time.wait(200)  # debounce

		# Drawing
		screen.fill(WHITE)
#		pygame.draw.rect(screen, BLUE, player.rect)
#		pygame.draw.rect(screen, GREEN, npc)

#=======================================================================
#				         Winning the Game
#=======================================================================

#		if key == 3:
#			print("You Win!")
#			game_won = True
				
		screen.fill(WHITE)
		all_sprites.draw(screen)
		
		if game_won == True:
			text = font.render("Great Job on finding the treasure!", True, GOLD)
			text_rect = text.get_rect(center = (WIDTH // 2, HEIGHT // 2))

			# Dark background behind the message.
			background = text_rect.inflate(30, 20)
			pygame.draw.rect(screen, BLACK, background)
			screen.blit(text, text_rect)

			restart_font = pygame.font.SysFont(None, 24)
			restart_text = restart_font.render("Press R to play again", True, GREEN)
			restart_rect = restart_text.get_rect(
				center=(WIDTH // 2, HEIGHT // 2 + 40)
			)
			screen.blit(restart_text, restart_rect)
			
			restart = input("Play Again?")
			
			if restart == "R" or restart == "r":
				zone = "1"
				keys = 0
				all_sprites, wall_sprites, player, start_point, rocks, left_wall, right_wall, top_wall, bottom_wall, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure, gas_tank, wetsuit, fins, sub_hull, propeller, radar, shark, squid, boss_one, boss_two, end_point = load_maze("maze" + level + ".txt")
				game_won = False

		pygame.display.flip()
		clock.tick(FPS)

#=======================================================================
#				        Ends the Function
#=======================================================================

	pygame.quit()

if __name__ == "__main__":
	main()
