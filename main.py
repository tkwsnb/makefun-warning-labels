from pathlib import Path

OBSERVATION = (
    "WARNING: This human has ignored 47 low-battery warnings, "
    "3 update reminders and 1 smoke alarm"
)
DISCLAIMER = (
    "the manufacturer accepts no responsibility for a user "
    "who treats every alert as a suggestion."
)


def build_entry() -> str:
    return "; ".join((OBSERVATION, DISCLAIMER))


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(build_entry().encode("utf-8"))


if __name__ == "__main__":
    main()
