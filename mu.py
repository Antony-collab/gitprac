import time
import sys

def print_lyrics():
    lyrics = [
        "Maybe it's 6:45",
        "Maybe I'm barely alive",
        "Maybe I have taken my shit for the last time, yeah",
        "Maybe I know that I am drunk",
        "Maybe I know you are the one",
        "Maybe you thinking it's better if you drive",
        ".....Oh, 'cause girls like you run 'round with guys like me",
        "Til sundown when I come through",
        "I need a girl like you, yeah"
    ]

    # Delays in seconds after printing each line (matching original song timing)
    delays = [0.7, 0.2, 0.5, 0.5, 0.5, 1.1, 0.5, 0.5, 0.3]

    print("Girls Like You: \n")
    time.sleep(1.2)  # initial delay before starting

    for i, line in enumerate(lyrics):
        for char in line:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(0.06)  # delay between characters for typewriter effect
        print()  # new line after whole line
        time.sleep(delays[i])  # delay before next line

# Run the function
print_lyrics()
