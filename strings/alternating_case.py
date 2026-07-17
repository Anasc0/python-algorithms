"""String transformation exercises."""


def alternating_case(text: str) -> str:
    """Uppercase characters at odd positions and lowercase at even ones."""
    return "".join(
        char.upper() if index % 2 else char.lower()
        for index, char in enumerate(text)
    )


def duplicate_characters(text: str) -> str:
    """Return a string in which every character occurs twice."""
    return "".join(char * 2 for char in text)
