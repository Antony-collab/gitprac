                                              

def print_beethoven_poem():
    lines = [
        "Soft notes echo from a lonely key,",
        "A gentle dance of memory.",
        "She walks in silence, through twilight air,",
        "A whisper of love that lingers there.",
        "",
        "Each note a touch, a passing sigh,",
        "A question asked, no one replies.",
        "The room is still, the past speaks true,",
        "Through every phrase, I think of you.",
        "",
        "Für Elise — not just a name,",
        "But feelings caught in sound and flame."
    ]

    delays = [
        2.5, 2.2, 2.7, 3.0,
        1.0,
        2.3, 2.3, 2.8, 3.0,
        1.0,
        2.5, 3.0
    ]

    print("\n🎹 Ludwig van Beethoven – Für Elise (Poetic Interpretation)\n")
    time.sleep(1.5)

    for i, line in enumerate(lines):
        for char in line:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(0.045)
        print()
        time.sleep(delays[i] if i < len(delays) else 2)

# Run it
print_beethoven_poem()
