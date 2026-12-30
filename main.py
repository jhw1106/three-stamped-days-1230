import os

TEXT = """THE BUILD — three stamped days

Company: Second Sole, shoe repair by message: send a photo of worn soles, get a quote before you travel.

Day 1 [STAMP: DAY-1-FOUNDED] First job for my AI hire, exactly: "Reply for a photo showing a cracked welt: name the fault, price $24–$31, say exact needs the shoe in hand, under 60 words." It returned 92 words, "premium craftsmanship" twice. My answer: "Too long; we don't say premium. Cut adjectives, keep the number." Corrected: 54 words, price first. Kept.

Day 2 [STAMP: DAY-2-OFFERED] Offered the hire the standing job: every photo reply, same rules. Second job: our Friday promise. It wrote "free laces if we're late" — honest, cheap, ours. Kept.

Day 3 [STAMP: DAY-3-ON-SALE] First product on sale: half-sole resole $18, photo quote in an hour, ready Friday or laces free. What fell short, plainly: bad-light photos still fool us on leather, and the page says so.
Build No. 3 · Code SOLE-DAY3
"""

def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(len(TEXT), path)

if __name__ == "__main__":
    main()
