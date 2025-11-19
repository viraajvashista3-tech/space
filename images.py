import pygame
pygame.init()
screen_width,screen_height = 500,500
display_surface = pygame.display.set_mode((screen_width,screen_height))
pygame.display.set_caption("Add image, and background")
background_image = pygame.transform.scale(pygame.image.load("sart.png").convert(),(screen_width,screen_height))
star_image = pygame.transform.scale(pygame.image.load("stars.png").convert_alpha(),(150,150))
star_rect = star_image.get_rect(center = (screen_width//2,screen_height//2-30))
text = pygame.font.Font(None,24).render("This is a blue supergiant star on a space background",True,pygame.Color("cyan"))
text_rect = text.get_rect(center = (screen_width//2,screen_height//2+110))
def game_loop():
    clock = pygame.time.Clock()
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        display_surface.blit(background_image,(0,0))
        display_surface.blit(star_image,star_rect)
        display_surface.blit(text,text_rect)
        pygame.display.flip()
        clock.tick(30)
    pygame.quit()
if __name__ == "__main__":
    game_loop()