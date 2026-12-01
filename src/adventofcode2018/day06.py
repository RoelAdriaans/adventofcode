from collections import Counter, namedtuple
from typing import Any

from adventofcode.utils.abstract import FileReaderSolution

Point = namedtuple("Point", "x y id")


class Day06:
    grid: dict[int, dict[int, Any]] = {}
    points: dict[int, Point] = {}
    max_x = 0
    max_y = 0

    def __init__(self):
        self.points = {}

    def yield_over_grid(self, extra=0):
        for y in range(self.max_y + extra):
            for x in range(self.max_x + extra):
                yield x, y

    def generate_points(self, input_string):
        """Generate a grid based on the input string."""
        id = 1
        for line in input_string:
            x, y = line.split(",")
            x = int(x)
            y = int(y)
            new_point = Point(x=x, y=y, id=id)
            self.points[id] = new_point
            id += 1

        self.max_x = max([p.x for p in self.points.values()])
        self.max_y = max([p.y for p in self.points.values()])

    def generate_grid(self):
        """
        Generate a grid based on the points in `self.grid`
        """
        self.grid = {}
        for x in range(self.max_x + 5):
            self.grid[x] = {}
            for y in range(self.max_y + 5):
                self.grid[x][y] = False

        for point in self.points.values():
            self.grid[point.x][point.y] = point

    def print_grid(self):
        """Print the grid to the standard output."""
        print()
        for y in range(self.max_y + 5):
            for x in range(self.max_x + 5):
                if self.grid[x][y]:
                    char = self.grid[x][y].id + 64
                    print(chr(char), end="")
                else:
                    print(".", end="")
            print()

    def generate_distance(self):
        """
        For every point in the grid, locate the closest point using
        Manhattan distance.
        """
        for x, y in self.yield_over_grid(extra=5):
            if self.grid[x][y] is not False:
                # Skip grids that are already filled in
                continue
            # Loop over every point in the grid, and compute the closest point
            test_point = Point(x=x, y=y, id=0)
            closest_point = self.compute_closest_point(test_point)
            if closest_point:
                self.grid[x][y] = closest_point

    def compute_closest_point(self, point: Point) -> Point | bool:
        """
        For Point `point`, return the closest point. If multiple points
        have the same closest distance, we return False
        """
        # @TODO Refactor this to create a list of distances, sort this list,
        #   Check if there the lowest and lowest+1 doesn't have the same distance
        #   And return the distance if there is no tie, or return False
        min_distance = self.max_x + self.max_y
        min_point: Point | bool = False
        for test_point in self.points.values():
            distance = self.compute_distance(
                point.x, point.y, test_point.x, test_point.y
            )
            if min_point and distance == min_distance:
                # We already multiple claims for this distance.
                # If we don't get a distance that is lower that the current one, we set
                # the closest point to None. If we then find a closer point we return
                # that point, or we return false.
                min_point = False

            if distance < min_distance:
                min_distance = distance
                min_point = test_point

        return min_point

    def compute_biggest_area(self) -> int:
        """
        Compute the number of points of the biggest area

        Loop over the grid, and add points to the Point Counter.
        If a point connects to the edge of out grid, it's infinite and we ignore this
        point.
        :return:
        """
        # Loop over the grid, and do stuff;
        point_cnt: Counter[int] = Counter()
        for id in self.points:
            point_cnt[id] = 0

        for x, y in self.yield_over_grid(extra=1):
            point = self.grid[x][y]
            if point:
                if (x == 0) or (y == 0) or (x == self.max_x) or (y == self.max_y):
                    # We are on the edge, exclude this point;
                    point_cnt[point.id] = False
                elif point_cnt[point.id] is not False:
                    point_cnt[point.id] += 1

        # Return the biggest area
        return point_cnt.most_common(1)[0][1]

    @staticmethod
    def compute_distance(a: int, b: int, x: int, y: int) -> int:
        """
        Compute the Manhattan distance between points (a, b) and (x, y)
        """
        res = abs(a - x) + abs(b - y)
        return res


class Day06PartA(Day06, FileReaderSolution):
    def solve(self, input_data: str) -> int:
        input_lines = input_data.splitlines()
        self.generate_points(input_lines)
        self.generate_grid()
        self.generate_distance()
        result = self.compute_biggest_area()
        return result


class Day06PartB(Day06, FileReaderSolution):
    def get_score_for_location(self, x: int, y: int, max_score: int = 32) -> int:
        """
        Compute the score for location at (x, y), and return then the score goes over
        max_score.
        """
        total_score = 0
        for point in self.points.values():
            score = self.compute_distance(x, y, point.x, point.y)
            total_score += score
            if total_score >= max_score:
                return False
        return total_score

    def compute_area(self, max_score: int = 32) -> int:
        """Compute how many points points have the maximum manhattan distance of
        `max_score` to all the other points
        """
        points = 0
        for x, y in self.yield_over_grid(extra=5):
            score = self.get_score_for_location(x, y, max_score)
            if score:
                points += 1
        return points

    def solve(self, input_data: str, max_score: int = 10_000) -> int:
        input_lines = input_data.splitlines()
        self.generate_points(input_lines)
        self.generate_grid()
        result = self.compute_area(max_score)
        return result
