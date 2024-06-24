import click
import json
from dep_graph_viz.graph import DependencyGraph
from dep_graph_viz.parsers import parse_dependency_file
from dep_graph_viz.renderer import render_svg


@click.command()
@click.option("--file", "-f", required=True, help="Dependency file to visualize")
@click.option("--output", "-o", default="deps.svg", help="Output file")
@click.option("--format", "fmt", type=click.Choice(["svg", "html"]), default="svg")
@click.option("--vulns", help="JSON file with vulnerability data")
def main(file, output, fmt, vulns):
    """Visualize dependency trees and highlight vulnerable paths."""
    graph = parse_dependency_file(file)

    if vulns:
        with open(vulns) as f:
            vuln_data = json.load(f)
        for v in vuln_data:
            graph.mark_vulnerable(v["name"], v.get("version", ""), v.get("severity", "HIGH"))

    if fmt == "svg":
        render_svg(graph, output)
    else:
        from dep_graph_viz.html_renderer import render_html
        render_html(graph, output)

    click.echo(f"Graph written to {output}")

    vuln_paths = graph.get_vulnerable_paths()
    if vuln_paths:
        click.echo(f"\nFound {len(vuln_paths)} vulnerable path(s):")
        for path in vuln_paths:
            click.echo(f"  {" -> ".join(path)}")
