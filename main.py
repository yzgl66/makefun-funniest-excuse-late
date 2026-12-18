"""One-line excuse for being late.

Prints a single, hopefully funny, excuse to the terminal.
No dependencies, no arguments, just run it.
"""


def excuse() -> str:
    """Return the excuse of the day."""
    return (
        "Sorry I'm late - my alarm clock demanded overtime pay, "
        "so my pillow had to negotiate its release."
    )


def main() -> None:
    print(excuse())


if __name__ == "__main__":
    main()
