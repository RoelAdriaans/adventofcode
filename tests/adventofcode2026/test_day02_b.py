import pytest

from adventofcode2026.day02 import Day02PartB


class TestDay02PartB:
    @pytest.mark.parametrize(
        ("input_data", "expected_result"),
        [
            ("rybryb", 32),
            ("vrvbvg", 33),
            ("groovyyoyo", 55),
            ("roygbvroygbvroygbv", 103),
        ],
    )
    def test_day02b_solve(self, input_data, expected_result):
        solution = Day02PartB()
        result = solution.solve(input_data)
        assert result == expected_result

    @pytest.mark.xfail(reason="Not yet implemented", raises=NotImplementedError)
    def test_day02b_data(self):
        """Result we got when we did the real solution"""
        solution = Day02PartB()
        res = solution("day_02/day02.txt")
        assert res == 6511
