import logging

from adventofcode.utils.abstract import FileReaderSolution

logger = logging.getLogger(__name__)


class Day02:
    pass


class Day02PartA(Day02, FileReaderSolution):
    def solve(self, input_data: str) -> int:
        program = input_data.strip()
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


class Day02PartB(Day02, FileReaderSolution):
    def solve(self, input_data: str) -> int:
        raise NotImplementedError
