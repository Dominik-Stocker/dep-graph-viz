from dataclasses import dataclass, field
from typing import Optional


@dataclass
class Node:
    name: str
    version: str = ""
    is_vulnerable: bool = False
    severity: str = ""
    children: list = field(default_factory=list)


class DependencyGraph:
    def __init__(self):
        self.root_nodes = []
        self._all_nodes = {}

    def add_dependency(self, name, version="", parent=None):
        key = f"{name}@{version}"
        if key not in self._all_nodes:
            node = Node(name=name, version=version)
            self._all_nodes[key] = node
        else:
            node = self._all_nodes[key]

        if parent is None:
            if node not in self.root_nodes:
                self.root_nodes.append(node)
        else:
            parent_key = f"{parent}"
            if parent_key in self._all_nodes:
                self._all_nodes[parent_key].children.append(node)

        return node

    def mark_vulnerable(self, name, version="", severity="HIGH"):
        key = f"{name}@{version}"
        if key in self._all_nodes:
            self._all_nodes[key].is_vulnerable = True
            self._all_nodes[key].severity = severity

    def get_vulnerable_paths(self):
        paths = []
        for root in self.root_nodes:
            self._find_vuln_paths(root, [root.name], paths)
        return paths

    def _find_vuln_paths(self, node, current_path, paths):
        if node.is_vulnerable:
            paths.append(list(current_path))
        for child in node.children:
            self._find_vuln_paths(child, current_path + [child.name], paths)
