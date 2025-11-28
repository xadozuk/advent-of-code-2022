import time
from enum import Enum


def main():
    with open("day02/input.txt") as f:
        input = f.read().strip()

    start = time.time_ns()
    print(
        "Part 1: ", part_1(input), " [", (time.time_ns() - start) / 1e6, "ms]", sep=""
    )

    start = time.time_ns()
    print(
        "Part 2: ", part_2(input), " [", (time.time_ns() - start) / 1e6, "ms]", sep=""
    )


class Play(Enum):
    ROCK = 1
    PAPER = 2
    SCISSORS = 3


PLAY_MAP = {
    "A": Play.ROCK,
    "B": Play.PAPER,
    "C": Play.SCISSORS,
    "X": Play.ROCK,
    "Y": Play.PAPER,
    "Z": Play.SCISSORS,
}


def score(me, opponent):
    if me == opponent:
        return 3
    elif (
        (me == Play.ROCK and opponent == Play.SCISSORS)
        or (me == Play.PAPER and opponent == Play.ROCK)
        or (me == Play.SCISSORS and opponent == Play.PAPER)
    ):
        return 6
    else:
        return 0


def round_score(me, opponent):
    return me.value + score(me, opponent)


def find_move(opponent: Play, result: str) -> Play:
    if result == "Y":
        return opponent
    elif result == "X":  # Loose
        match opponent:
            case Play.ROCK:
                return Play.SCISSORS
            case Play.SCISSORS:
                return Play.PAPER
            case Play.PAPER:
                return Play.ROCK
    else:  # Win
        match opponent:
            case Play.ROCK:
                return Play.PAPER
            case Play.PAPER:
                return Play.SCISSORS
            case Play.SCISSORS:
                return Play.ROCK


def part_1(input: str):
    total = 0

    for round in input.splitlines():
        opponent, me = map(lambda p: PLAY_MAP[p], round.split(" "))

        total += round_score(me, opponent)

    return total


def part_2(input: str):
    total = 0

    for round in input.splitlines():
        play, result = round.split(" ")
        opponent = PLAY_MAP[play]

        my_move = find_move(opponent, result)

        total += round_score(my_move, opponent)

    return total


if __name__ == "__main__":
    main()
