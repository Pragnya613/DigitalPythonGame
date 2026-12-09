#If player in Zone 1
				if (pygame.sprite.collide_rect(player, right_wall_sprites) and zone == "1"):
					screen.blit
					zone = "2"
					all_sprites, wall_sprites, player, rocks, left_wall, right_wall, top_wall, bottom_wall, store_wall, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, shark, squid, boss_one, boss_two = load_maze("level" + zone + ".txt")
				elif (pygame.sprite.collide_rect(player, bottom_wall_sprites) and zone == "1"): 
					screen.blit
					zone = "4"
					all_sprites, wall_sprites, player, rocks, left_wall, right_wall, top_wall, bottom_wall, store_wall, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, shark, squid, boss_one, boss_two = load_maze("level" + zone + ".txt")

#If player in Zone 2
				if (pygame.sprite.collide_rect(player, left_wall_sprites) and zone == "2"):
					screen.blit
					zone = "1"
					all_sprites, wall_sprites, player, rocks, left_wall, right_wall, top_wall, bottom_wall, store_wall, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, shark, squid, boss_one, boss_two = load_maze("level" + zone + ".txt")
					
				elif (pygame.sprite.collide_rect(player, right_wall) and zone == "2"): 
					screen.blit
					zone = "3"
					all_sprites, wall_sprites, player, rocks, left_wall, right_wall, top_wall, bottom_wall, store_wall, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, shark, squid, boss_one, boss_two = load_maze("level" + zone + ".txt")
					
				elif (pygame.sprite.collide_rect(player, bottom_wall) and zone == "2"):
					screen.blit
					zone = "5"
					all_sprites, wall_sprites, player, rocks, left_wall, right_wall, top_wall, bottom_wall, store_wall, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, shark, squid, boss_one, boss_two = load_maze("level" + zone + ".txt")
					
#If player in Zone 3
				if (pygame.sprite.collide_rect(player, left_wall) and zone == "3"):
					screen.blit
					zone = "2"
					all_sprites, wall_sprites, player, rocks, left_wall, right_wall, top_wall, bottom_wall, store_wall, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, shark, squid, boss_one, boss_two = load_maze("level" + zone + ".txt")
					
				elif (pygame.sprite.collide_rect(player, bottom_wall) and zone == "3"): 
					screen.blit
					zone = "6"
					all_sprites, wall_sprites, player, rocks, left_wall, right_wall, top_wall, bottom_wall, store_wall, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, shark, squid, boss_one, boss_two = load_maze("level" + zone + ".txt")

#If player in Zone 5
				if (pygame.sprite.collide_rect(player, top_wall) and zone == "5"):
					screen.blit
					zone = "2"
					all_sprites, wall_sprites, player, rocks, left_wall, right_wall, top_wall, bottom_wall, store_wall, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, shark, squid, boss_one, boss_two = load_maze("level" + zone + ".txt")
					player.rect.x = old_x
					player.rect.y += 2
				elif (pygame.sprite.collide_rect(player, right_wall) and zone == "5"): 
					screen.blit
					zone = "6"
					all_sprites, wall_sprites, player, rocks, left_wall, right_wall, top_wall, bottom_wall, store_wall, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, shark, squid, boss_one, boss_two = load_maze("level" + zone + ".txt")
					player.rect.x += 2
					player.rect.y = old_y
				elif (pygame.sprite.collide_rect(player, bottom_wall) and zone == "5"):
					screen.blit
					zone = "8"
					all_sprites, wall_sprites, player, rocks, left_wall, right_wall, top_wall, bottom_wall, store_wall, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, shark, squid, boss_one, boss_two = load_maze("level" + zone + ".txt")
					player.rect.x = old_x
					player.rect.y -= 2
				elif (pygame.sprite.collide_rect(player, left_wall) and zone == "5"):
					screen.blit
					zone = "4"
					all_sprites, wall_sprites, player, rocks, left_wall, right_wall, top_wall, bottom_wall, store_wall, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, shark, squid, boss_one, boss_two = load_maze("level" + zone + ".txt")
					player.rect.x -= 2
					player.rect.y = old_y
#If player in Zone 6
				if (pygame.sprite.collide_rect(player, top_wall) and zone == "6"):
					screen.blit
					zone = "3"
					all_sprites, wall_sprites, player, rocks, left_wall, right_wall, top_wall, bottom_wall, store_wall, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, shark, squid, boss_one, boss_two = load_maze("level" + zone + ".txt")
					player.rect.x = old_x
					player.rect.y -= 2
				elif (pygame.sprite.collide_rect(player, left_wall) and zone == "6"): 
					screen.blit
					zone = "5"
					all_sprites, wall_sprites, player, rocks, left_wall, right_wall, top_wall, bottom_wall, store_wall, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, shark, squid, boss_one, boss_two = load_maze("level" + zone + ".txt")
					player.rect.x -= 2
					player.rect.y = old_y
				elif (pygame.sprite.collide_rect(player, bottom_wall) and zone == "6"):
					screen.blit
					zone = "9"
					all_sprites, wall_sprites, player, rocks, left_wall, right_wall, top_wall, bottom_wall, store_wall, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, shark, squid, boss_one, boss_two = load_maze("level" + zone + ".txt")
					player.rect.x = old_x
					player.rect.y -= 2
#If player in Zone 7
				if (pygame.sprite.collide_rect(player, right_wall) and zone == "7"):
					screen.blit
					zone = "8"
					all_sprites, wall_sprites, player, rocks, left_wall, right_wall, top_wall, bottom_wall, store_wall, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, shark, squid, boss_one, boss_two = load_maze("level" + zone + ".txt")
					player.rect.x += 2
					player.rect.y = old_y
				elif (pygame.sprite.collide_rect(player, top_wall) and zone == "7"): 
					screen.blit
					zone = "4"
					all_sprites, wall_sprites, player, rocks, left_wall, right_wall, top_wall, bottom_wall, store_wall, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, shark, squid, boss_one, boss_two = load_maze("level" + zone + ".txt")
					player.rect.x = old_x
					player.rect.y += 2
#If player in Zone 8
				if (pygame.sprite.collide_rect(player, left_wall) and zone == "8"):
					screen.blit
					zone = "7"
					all_sprites, wall_sprites, player, rocks, left_wall, right_wall, top_wall, bottom_wall, store_wall, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, shark, squid, boss_one, boss_two = load_maze("level" + zone + ".txt")
					player.rect.x -= 2
					player.rect.y = old_y
				elif (pygame.sprite.collide_rect(player, right_wall) and zone == "8"): 
					screen.blit
					zone = "9"
					all_sprites, wall_sprites, player, rocks, left_wall, right_wall, top_wall, bottom_wall, store_wall, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, shark, squid, boss_one, boss_two = load_maze("level" + zone + ".txt")
					player.rect.x += 2
					player.rect.y = old_y
				elif (pygame.sprite.collide_rect(player, top_wall) and zone == "8"):
					screen.blit
					zone = "5"
					all_sprites, wall_sprites, player, rocks, left_wall, right_wall, top_wall, bottom_wall, store_wall, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, shark, squid, boss_one, boss_two = load_maze("level" + zone + ".txt")
					player.rect.x = old_x
					player.rect.y += 2
#If player in Zone 9
				if (pygame.sprite.collide_rect(player, left_wall) and zone == "9"):
					screen.blit
					zone = "8"
					all_sprites, wall_sprites, player, rocks, left_wall, right_wall, top_wall, bottom_wall, store_wall, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, shark, squid, boss_one, boss_two = load_maze("level" + zone + ".txt")
					player.rect.x -= 2
					player.rect.y = old_y
				elif (pygame.sprite.collide_rect(player, top_wall) and zone == "9"): 
					screen.blit
					zone = "6"
					all_sprites, wall_sprites, player, rocks, left_wall, right_wall, top_wall, bottom_wall, store_wall, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, shark, squid, boss_one, boss_two = load_maze("level" + zone + ".txt")
					player.rect.x = old_x
					player.rect.y += 2
				elif (pygame.sprite.collide_rect(player, right_wall) or pygame.sprite.collide_rect(player, bottom_wall)) and zone == "9" and key == 3: 
					screen.blit
					player.rect.x = old_x
					player.rect.y = old_y
					#Setting the level to 3 and loading in the last level of the game
					game_won = True
					print(game_won)
					#zone = "10"
					a#ll_sprites, wall_sprites, player, rocks, left_wall, right_wall, top_wall, bottom_wall, store_wall, land, lava, sand_dollar, bone, coral, kelp, water, helpful_npc, treasure, key, gas_tank, wetsuit, fins, sub_hull, propeller, radar, shark, squid, boss_one, boss_two = load_maze("level" + zone + ".txt")

					#Indicates the start of the last level
					text = font.render("LEVEL 2", True, GOLD)
					text_rect = text.get_rect(center = (WIDTH // 2, HEIGHT // 2))

					background = text_rect.inflate(30, 20)
					pygame.draw.rect(screen, BLACK, background)
					screen.blit(text, text_rect)
				
				if (pygame.sprite.Sprite(player, top_wall) and zone == "4"):
