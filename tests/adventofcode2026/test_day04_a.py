import pytest

from adventofcode2026.day04 import Day04PartA


class TestDay04PartA:
    def test_day04a_testdata(self, testdata):
        solution = Day04PartA()
        result = solution.solve(testdata)
        assert result == 16

    @pytest.mark.parametrize(
        ("input_data", "expected_result"),
        [
            ("rgbrgbrgbr", 3),
            # ("?rv", 2),
            # ("??bg?v??", 4),
            # ("o??v???y", 5),
            # ("??b?????", 1),
            # ("???", 1),
        ],
    )
    def test_day04a_solve(self, input_data, expected_result):
        solution = Day04PartA()
        result = solution.solve(input_data)
        assert result == expected_result

    @pytest.mark.xfail(reason="Not yet implemented", raises=NotImplementedError)
    def test_day04a_data(self):
        """Result we got when we did the real solution"""
        solution = Day04PartA()
        res = solution("day_04/day04.txt")
        assert res == 0
