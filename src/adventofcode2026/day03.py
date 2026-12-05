from adventofcode.utils.abstract import FileReaderSolution


class Day03:
    @staticmethod
    def create_trees(input_data: str) -> set[tuple[tuple, tuple]]:
        trees = set()
        for row, line in enumerate(input_data.splitlines()):
            for col, char in enumerate(line):
                if char == "#":
                    trees.add((row, col))
        return trees


class Day03PartA(Day03, FileReaderSolution):
    def solve(self, input_data: str) -> int:
        size = len(input_data.splitlines())
        trees = self.create_trees(input_data)

        found_pairs = 0
        for tree in trees:
            # We have to check if there are trees at the positions +1 ... len(row)
            for delta_y in range(1, size):
                search_locations = {
                    (tree[0], tree[1]),
                    (tree[0], tree[1] + delta_y),
                    (tree[0] + delta_y, tree[1]),
                    (tree[0] + delta_y, tree[1] + delta_y),
                }
                if all(location in trees for location in search_locations):
                    found_pairs += 1

        return found_pairs


class Day03PartB(Day03, FileReaderSolution):
    def solve(self, input_data: str) -> int:
        size = len(input_data.splitlines())
        trees = self.create_trees(input_data)

        found_pairs = 0
        for tree in trees:
            # We have to check if there are trees at the positions +1 ... len(row)
            for delta_y in range(1, size):
                search_locations = {
                    (tree[0], tree[1]),
                    (tree[0], tree[1] + delta_y),
                    (tree[0] + delta_y, tree[1]),
                    (tree[0] + delta_y, tree[1] + delta_y),
                }
                if all(location in trees for location in search_locations):
                    found_pairs += 1

        return found_pairs
