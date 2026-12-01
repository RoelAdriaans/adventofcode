import re

from adventofcode.utils.abstract import FileReaderSolution


class TimedNode:
    name: str
    seconds_worked_on = 0
    seconds_to_work = 0

    def __init__(self, name: str, extra_seconds: int = 0):
        self.name = name
        # Compute home many seconds we have left
        self.seconds_to_work = ord(name) - ord("A") + extra_seconds + 1

    def is_complete(self):
        return self.seconds_to_work <= self.seconds_worked_on

    def work(self):
        if self.time_left() > 0:
            self.seconds_worked_on += 1

    def time_left(self) -> int:
        return self.seconds_to_work - self.seconds_worked_on

    def __repr__(self):
        return f"{self.name} ({self.seconds_to_work} - {self.seconds_worked_on})"


class Day07:
    def __init__(self) -> None:
        self.node_tree: dict[str, list[str]] = {}
        self.walked_nodes: list[str] = []
        self.nodes_worked_on: list[str] = []

    @staticmethod
    def parse_string(input_string: str) -> tuple[str, str]:
        """
        Parse a string and return the in and out nodes.
        Example input:
        "Step C must be finished before step A can begin.",

        Returns:
        (C, A)

        """
        regex = (
            "Step (?P<before>[A-Z]) must be finished before step "
            "(?P<after>[A-Z]) can begin."
        )
        matches = re.match(regex, input_string)
        if matches is None:
            raise ValueError(f"Invalid line: {input_string}")
        return matches["before"], matches["after"]

    @staticmethod
    def parse_strings(input_strings) -> list[tuple[str, str]]:
        """Parse strings into tuples"""
        return [Day07.parse_string(line) for line in input_strings]

    def build_tree(self, nodes: list[tuple[str, str]]):
        """Build a tree of the nodes in `nodes`.
        Nodes is a tuple in the pair (Before, After)
        """
        for node in nodes:
            if node[0] in self.node_tree:
                self.node_tree[node[0]].append(node[1])
            else:
                self.node_tree[node[0]] = [node[1]]
            # Also add the children as Nodes.
            if node[1] not in self.node_tree:
                self.node_tree[node[1]] = []

    def get_parent(self, child: str) -> list[str]:
        """Return the parent(s) of this child as a list"""
        parents = []
        for node, children in self.node_tree.items():
            if child in children:
                parents.append(node)

        return sorted(parents)

    def validate_node_ready(self, search_node: str):
        """Validate if we can visit this node. This is true when the parent of
        this node is in visited_node
        """
        for node, children in self.node_tree.items():
            if search_node in children:
                # We have a parent!
                if node not in self.walked_nodes:
                    # Our parent hasn't been visited yet.
                    return False
        return True

    def walk_tree(self, root_node):
        """Walk the tree, and see the order"""
        # First we have to add the starting node to our result, and visited list
        self.walked_nodes = []
        self.walked_nodes.append(root_node)
        while len(self.walked_nodes) < len(self.node_tree):
            # For a node to be ready, the parent needs to be in visited_nodes
            next_node = self.get_next_node()
            self.walked_nodes.append(str(next_node))

        return "".join(self.walked_nodes)

    def get_next_node(self) -> str | bool:
        valid_nodes = []
        for node in self.node_tree:
            if (
                node not in self.walked_nodes
                and node not in self.nodes_worked_on
                and self.validate_node_ready(node)
            ):
                valid_nodes.append(node)
        if valid_nodes:
            valid_nodes = sorted(valid_nodes)
            next_node = valid_nodes[0]
            return next_node
        else:
            return False

    def get_root(self) -> str:
        """Get the root node and return this as String.

        The root is defined as a key without parents.
        If there are multiple parents, sort them.
        """
        nodes_with_parents = list(self.node_tree.keys())
        for children in self.node_tree.values():
            for child in children:
                if child in nodes_with_parents:
                    nodes_with_parents.remove(child)
        return min(nodes_with_parents)

    def walk_tree_with_helpers(self, extra_time: int = 60, num_workers: int = 5) -> int:
        """
        Walk the tree, but we now have helpers!
        """
        current_second = 0
        work_nodes = {name: TimedNode(name, extra_time) for name in self.node_tree}
        # We start at second 0.
        # The first worker will start on the root_node
        workers: list[TimedNode | None] = [None for _ in range(num_workers)]

        while len(self.walked_nodes) < len(self.node_tree):
            self.nodes_worked_on = [x.name for x in workers if x]
            for idx, worker in enumerate(workers):
                # Loop over the workers, and let them work!
                if worker:
                    worker.work()
                    if worker.is_complete():
                        self.walked_nodes.append(worker.name)
                        workers[idx] = None
            # All our workers have worked, or not. Let's see if there are any free
            # workers.
            for idx, worker in enumerate(workers):
                # Check if worker is free
                if not worker:
                    # Check if we have a node we can assign to this worker:
                    free_node = self.get_next_node()
                    if free_node:
                        workers[idx] = work_nodes[str(free_node)]
                        self.nodes_worked_on = [x.name for x in workers if x]

            current_second += 1
        return current_second - 1


class Day07PartA(Day07, FileReaderSolution):
    def solve(self, input_data: str) -> str:
        input_lines = input_data.strip().split("\n")
        nodes = self.parse_strings(input_lines)
        self.build_tree(nodes)
        root_node = self.get_root()
        result = self.walk_tree(root_node)
        return result


class Day07PartB(Day07, FileReaderSolution):
    def solve(self, input_data: str, extra_time: int = 60, num_workers: int = 5) -> int:
        input_lines = input_data.strip().split("\n")
        nodes = self.parse_strings(input_lines)
        self.build_tree(nodes)
        result = self.walk_tree_with_helpers(
            extra_time=extra_time, num_workers=num_workers
        )
        return result
