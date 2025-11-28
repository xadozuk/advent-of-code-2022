import time


def main():
    with open("day01/input.txt") as f:
        input = f.read().strip()

    start = time.time_ns()
    print(
        "Part 1: ", part_1(input), " [", (time.time_ns() - start) / 1e6, "ms]", sep=""
    )

    start = time.time_ns()
    print(
        "Part 2: ", part_2(input), " [", (time.time_ns() - start) / 1e6, "ms]", sep=""
    )


def sum_elfs(input):
    elfs = [0]

    for line in input.splitlines():
        if line == "":
            elfs.append(0)
        else:
            elfs[-1] = elfs[-1] + int(line)

    return elfs


def part_1(input: str):
    return max(sum_elfs(input))


def part_2(input):
    return sum(sorted(sum_elfs(input), reverse=True)[:3])


if __name__ == "__main__":
    main()
