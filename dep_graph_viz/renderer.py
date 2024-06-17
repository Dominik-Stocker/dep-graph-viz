import graphviz

SEVERITY_COLORS = {
    "CRITICAL": "#dc2626",
    "HIGH": "#ea580c",
    "MEDIUM": "#ca8a04",
    "LOW": "#16a34a",
}


def render_svg(graph, output_path):
    dot = graphviz.Digraph(format="svg")
    dot.attr(rankdir="LR", bgcolor="#0d1117")
    dot.attr("node", shape="box", style="rounded,filled", fillcolor="#161b22",
             fontcolor="#c9d1d9", color="#30363d", fontname="Helvetica")
    dot.attr("edge", color="#30363d")

    visited = set()
    for root in graph.root_nodes:
        _add_node(dot, root, visited)

    dot.render(output_path.replace(".svg", ""), cleanup=True)


def _add_node(dot, node, visited):
    key = f"{node.name}@{node.version}"
    if key in visited:
        return
    visited.add(key)

    label = f"{node.name}\n{node.version}" if node.version else node.name
    attrs = {}

    if node.is_vulnerable:
        color = SEVERITY_COLORS.get(node.severity, "#ea580c")
        attrs = {"fillcolor": color, "fontcolor": "white", "color": color}

    dot.node(key, label, **attrs)

    for child in node.children:
        child_key = f"{child.name}@{child.version}"
        _add_node(dot, child, visited)
        edge_attrs = {}
        if child.is_vulnerable:
            edge_attrs = {"color": SEVERITY_COLORS.get(child.severity, "#ea580c"), "penwidth": "2"}
        dot.edge(key, child_key, **edge_attrs)
