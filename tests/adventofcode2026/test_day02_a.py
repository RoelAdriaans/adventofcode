import pytest

from adventofcode2026.day02 import Day02PartA


class TestDay02PartA:
    def test_day02a_testdata(self, testdata):
        solution = Day02PartA()
        result = solution.solve(testdata)
        assert result == 16

    @pytest.mark.parametrize(
        ("input_data", "expected_result"),
        [
            ("roygbv", 11),
            ("vbgyor", 30),
            ("vvvvvv", 35),
        ],
    )
    def test_day02a_solve(self, input_data, expected_result):
        solution = Day02PartA()
        result = solution.solve(input_data)
        assert result == expected_result

    @pytest.mark.xfail(reason="Not yet implemented", raises=NotImplementedError)
    def test_day02a_data(self):
        """Result we got when we did the real solution"""
        solution = Day02PartA()
        res = solution("day_02/day02.txt")
        assert res != 5098
        assert res == 3958
