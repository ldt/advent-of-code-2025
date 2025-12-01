def Lx(start: int, x: int) -> int:
    if start < 0 or start > 99:
        raise ValueError(f"{start} should be between 0 and 99 included")
    if x < 0:
        raise ValueError(f"{x} is negative, it is not allowed")

    if start >= x:
        return start - x
    else:
        return abs((100 - x + start) % 100)


def Rx(start: int, x: int) -> int:
    if start < 0 or start > 99:
        raise ValueError(f"{start} should be between 0 and 99 included")
    if x < 0:
        raise ValueError(f"{x} is negative, it is not allowed")

    return (start + x) % 100


def get_sequences_from_puzzle() -> list:
    sequences = []
    with open("day1.puzzle.txt", "r") as input_file_handler:
        sequences = input_file_handler.readlines()
    return sequences


def process_instruction(instruction: str, start: int) -> int:
    if len(instruction) == 0:
        raise ValueError(f"instruction {instruction} can not be empty")
    first_char = instruction[0].upper()
    if first_char not in ("L", "R"):
        raise ValueError(f"instruction {instruction} must start by a L or a R")
    value = int(instruction[1:])
    if value < 0:
        raise ValueError(f"value of {instruction} must belong to [0;99]")
    if first_char == "L":
        return Lx(start=start, x=value)
    else:
        return Rx(start=start, x=value)


if __name__ == "__main__":
    """
    The actual password is the number of times the dial is left pointing at 0 
    after any rotation in the sequence.
    """

    sequences = get_sequences_from_puzzle()
    start = 50
    nb_0 = 0
    for instruction in sequences:
        result = process_instruction(instruction, start)
        if result == 0:
            nb_0 += 1
        print(f"start: {start} - {instruction} => {result}")
        start = result

    print(f"Number of position=0 found: {nb_0}")
