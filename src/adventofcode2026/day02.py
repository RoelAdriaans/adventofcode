from collections import Counter

from adventofcode.utils.abstract import FileReaderSolution


class Day02:
    @staticmethod
    def compute_total(program: str) -> int:
        running_total = 0
        pointer = 0
        pattern = "roygbv"

        for waypoint in program:
            if pattern[pointer] == waypoint:
                # First match is true!
                running_total += len(pattern)

            while pattern[pointer] != waypoint:
                running_total += 1
                pointer = (pointer + 1) % len(pattern)
        return running_total


class Day02PartA(Day02, FileReaderSolution):
    def solve(self, input_data: str) -> int:
        program = input_data.strip()
        return self.compute_total(program)


class Day02PartB(Day02, FileReaderSolution):
    def solve(self, input_data: str) -> int:
        program = input_data.strip()
        # Find the most optimal solution
        # Let's use counter?
        cnt = Counter(program)
        sorted_program: list[str] = []
        for letter in "rvbgyo":
            sorted_program.extend(letter * cnt[letter])

        rearranged = "".join(sorted_program)

        return self.compute_total(rearranged)
