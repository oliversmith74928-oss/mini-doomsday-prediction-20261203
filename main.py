"""Write the doomsday prediction entry to the makefun output dir."""
import os


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # One fixed line: a specific day (leap day, which only exists
    # because the calendar cheats) plus a funny reason that fits it.
    # Deterministic: no randomness, no network, no clock reads.
    entry = (
        "February 29, 2032: leap day finally demands overtime, "
        "the calendar refuses to pay, and time quits \u2014 "
        "taking the world with it."
    )
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(entry + "\n")


if __name__ == "__main__":
    main()
