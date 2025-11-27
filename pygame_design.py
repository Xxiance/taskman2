import pygame
import textwrap

COLOR = {
        "black":(0,0,0),
        "white":(255,255,255),
        "yellow":(252, 186, 3),
        "violet_dark":(50, 35, 83),
        "violet_light":(76, 57, 117),
        "gray":(43,43,43),
        "gray_dark":(26, 26, 26)
        }

class draw_shapes:
    def rounded_square(surface, width, height, x_position, y_position, color = (0,0,0)):
        return pygame.draw.rect(surface, color, (x_position, y_position, width, height), border_radius=20)
    
    def square(surface, width, height, x_position, y_position, color= (0,0,0)):
        return pygame.draw.rect(surface, color, (x_position, y_position, width, height))
    
    def circle(surface, color, radius, x_position, y_position):
        return pygame.draw.circle(surface, color, (x_position,y_position), radius)
    
    def polygon(surface, color, points, width):
        return pygame.draw.polygon(surface, color, points, width)
    
    

class draw_text:
    quotes = [
            "Trust is the glue that holds relationships together.",
            "In a world of constant change, trust is the only constant.",
            "Trust is earned, not given.",
            "The foundation of any strong relationship is trust.",
            "To trust is to take a leap of faith.",
            "Trust is the currency of connection.",
            "Without trust, love is fragile.",
            "Trust: the bridge between two hearts.",
            "Betrayal shatters trust, but forgiveness can rebuild it.",
            "Trust is the quiet confidence that someone has your back.",
            "A promise made is trust gained; a promise broken is trust lost.",
            "Trust opens the door to vulnerability.",
            "The most valuable thing you can give someone is your trust.",
            "Trust is seeing beyond the present and believing in the future.",
            "When trust is broken, the pieces are sharp.",
            "Trust is a mirror: break it, and you'll always see the cracks.",
            "The deepest trust is found in unspoken understanding.",
            "Trust is the freedom to be yourself with another.",
            "To trust is to risk being hurt, but to not trust is to risk not living.",
            "Trust is the melody in the symphony of life.",
            "A single act of dishonesty can unravel years of trust.",
            "Trust is built brick by brick, but can fall with a single stone.",
            "The truest trust is unwavering, even in doubt.",
            "Trust is the calm in the storm of uncertainty.",
            "Trust is earned in drops and lost in buckets.",
            "When trust is present, fear is absent.",
            "Trust is the bedrock of all human endeavor.",
            "To trust another is to find peace within yourself.",
            "Trust is not about perfection, but about consistent effort.",
            "The purest trust requires no words.",
            "Trust is the silent agreement of souls.",
            "Where trust thrives, honesty blossoms.",
            "Trust is the anchor that keeps us steady.",
            "To earn trust, one must first be trustworthy.",
            "Trust is the gift you give when you truly believe.",
            "Trust is not blind, it sees with the heart.",
            "Trust is choosing to believe in the good.",
            "The highest form of trust is self-trust.",
            "Trust is the compass that guides our interactions.",
            "Without trust, there is no true partnership.",
            "Trust is found in consistency, not just words.",
            "To build trust, be transparent and true.",
            "Trust is the gentle hand that steadies you.",
            "The more you trust, the more you are trusted.",
            "Trust is the quiet strength that endures.",
            "Trust is the courage to rely on another.",
            "When trust is broken, apologize sincerely and act with integrity.",
            "Trust is the oxygen of healthy relationships.",
            "Trust is the ultimate act of faith in humanity.",
            "To restore trust, time and genuine effort are essential."
            ]
    def text(surface, text, x_position, y_position, size = 1, color = (0,0,0), font = "FFFFORWA.TTF" ):
        font = pygame.font.Font(font, size)
        text = font.render(text, True, color)
        text_rect = text.get_rect()
        text_rect.topleft = (x_position,y_position)   
        return(surface.blit(text,text_rect))
    
    def warped_text(surface, text, x_position, y_position, size, warping, color = (0, 0, 0), font="FFFFORWA.TTF"):
        font = pygame.font.Font(font, size)
        wrapped_text = textwrap.wrap(text,width=warping)
        line_height = font.get_linesize() + 15

        for line in wrapped_text:
            text = font.render(line, True, color)
            surface.blit(text, (x_position, y_position))
            y_position += line_height

        