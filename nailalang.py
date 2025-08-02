import time

def type_line_timed(text, typing_speed, after_delay):
    for char in text:
        ## lets count the time of per word and spd
        print(char, end="", flush=True)
        time.sleep(typing_speed)
    print()
    time.sleep(after_delay)
## the actual lyrics
nailiang_lyrics = [
    ("Alam ko naman", 0.14, 1),
    ("Kaibigan tayo", 0.15, 1.2),
    ("Kasalanan bang mahulog sayo?", 0.15, 1.3),
    ("Tumingin ka saakin", 0.16, 1.3),
    ("Gusto kong linawin", 0.15, 1.2),
    ("Nailiang kaba?", 0.14, 0.9),
    ("Pag tayo lang dalawa??", 0.14, 1),
    ("Sinasabi ko nga na", 0.14, 0.9),
    ("Atin ang mundo", 0.14, 1.2),
    ("Walang ibang tulad mooooo", 0.14, 1.2),
]

print("\n")
time.sleep(0.5)

for line, typing_duration, after_delay in nailiang_lyrics:
    type_line_timed(line, typing_duration, after_delay)
