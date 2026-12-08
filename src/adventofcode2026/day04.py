from enum import Enum
import re
from adventofcode.utils.abstract import FileReaderSolution


class Color(Enum):
    RED = "R"
    ORANGE = "o"
    YELLOW = "y"
    GREEN = "g"
    BLUE = "b"
    VIOLET = "v"


class Day04:
    pass


class Day04PartA(Day04, FileReaderSolution):

    @staticmethod
    def compute_cost(barcode:str)->int:
        """Compute the cost of this barcode"""
        # rgbrgbrgbr return 3
        # We have to find out how many instructions it takes to print
        # If the whole line is a question mark, return 1
        unique_characters = set(barcode)
        if set(unique_characters) == {"?"}:
            return 1

        # Let's build a string and see if it works:
        test_barcode = ""
        instructions = 0
        for char in barcode:
            test_barcode += char
            instructions += 1
            if test_barcode == barcode:
                return instructions
            # Maybe our repeating pattern works already





        return instructions

    def solve(self, input_data: str) -> int:
        return sum(self.compute_cost(barcode) for barcode in input_data.splitlines())


class Day04PartB(Day04, FileReaderSolution):
    def solve(self, input_data: str) -> int:
        raise NotImplementedError
