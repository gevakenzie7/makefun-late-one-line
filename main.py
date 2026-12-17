"""One Line: The Funniest Excuse for Being Late to Work ($2/10).

Recall (type 2 excuse, playbook sections 13/30): literal "Sorry I'm
late" voice spoken to the boss, one canonical scene, a causal number,
beat two escalates with a new fact, declarative sting with the funny
word last. Variants raced: train-left-early, bus-driver-directions,
cat-on-alarm, Maps-optimist, wrong-building, keys-in-a-safe-place;
the trapped-lift podcast pitch won on originality plus a concrete
20-minute cost. Entry is 119 of the 140-character cap.
"""
import os

ENTRY = (
    "Sorry I'm late, boss — the lift stopped between floors, and the "
    "man beside me used all 20 minutes to pitch his podcast."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
