from collections import Counter
from math import prod

from adventofcodeutils.parsing import extract_digits_from_string

from adventofcode.utils.abstract import FileReaderSolution


class Day01:
    pass


class Day01PartA(Day01, FileReaderSolution):
    def solve(self, input_data: str) -> int:
        numbers = extract_digits_from_string(input_data)
        # Return the product of the 3 most common items
        cnt = Counter(numbers)
        return prod([x[0] for x in cnt.most_common(3)])


class Day01PartB(Day01, FileReaderSolution):
    def solve(self, input_data: str) -> int:
        # Return the product of the 3 least common items
        numbers = extract_digits_from_string(input_data)
        cnt = Counter(numbers)
        return prod([x[0] for x in cnt.most_common()[-3:]])
