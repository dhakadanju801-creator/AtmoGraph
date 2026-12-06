import csv
from pathlib import Path
import networkx as nx

BASE_DIR = Path(__file__).resolve().parent.parent

ENTITIES_FILE = BASE_DIR / "data" / "processed" / "news_entities.csv"
RELATIONSHIPS_FILE = BASE_DIR / "data" / "processed" / "news_relationships.csv"
OUTPUT_DIR = BASE_DIR / "outputs"


def load_csv(path, required_columns):
    with open(path, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        columns = reader.fieldnames or []
        missing = [column for column in required_columns if column not in columns]

        if missing:
            raise ValueError(
                f"{path.name} needs columns {required_columns}; found {columns}"
            )

        return list(reader)


def build_graph(entities, relationships):
    graph = nx.DiGraph(name="AtmoGraph Supply Chain Knowledge Graph")

    for row in entities:
        name = row["Entity"].strip()
        entity_type = row["Type"].strip()

        if name:
            graph.add_node(name, entity_type=entity_type)

    for row in relationships:
        source = row["Source"].strip()
        target = row["Target"].strip()
        relation = row["Relationship"].strip()

        if source and target and relation:
            if source not in graph:
                graph.add_node(source, entity_type="Unknown")
            if target not in graph:
                graph.add_node(target, entity_type="Unknown")

            graph.add_edge(source, target, relationship=relation)

    return graph


def save_graph_image(graph, output_path):
    try:
        import matplotlib.pyplot as plt

        plt.figure(figsize=(11, 7))
        positions = nx.spring_layout(graph, seed=42)

        nx.draw_networkx(
            graph,
            positions,
            with_labels=True,
            node_size=2200,
            font_size=9,
            arrows=True,
        )

        edge_labels = nx.get_edge_attributes(graph, "relationship")
        nx.draw_networkx_edge_labels(
            graph, positions, edge_labels=edge_labels, font_size=8
        )

        plt.title("AtmoGraph - Supply Chain Knowledge Graph")
        plt.axis("off")
        plt.tight_layout()
        plt.savefig(output_path, dpi=200, bbox_inches="tight")
        plt.close()

        print(f"Graph image saved: {output_path}")

    except ImportError:
        print("Matplotlib is not installed; PNG image skipped.")
        print("Install it with: pip install matplotlib")


def main():
    print("\n===== ATMOGRAPH LOCAL KNOWLEDGE GRAPH =====")

    entities = load_csv(ENTITIES_FILE, ["Entity", "Type"])
    relationships = load_csv(
        RELATIONSHIPS_FILE, ["Source", "Relationship", "Target"]
    )

    graph = build_graph(entities, relationships)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    graphml_path = OUTPUT_DIR / "atmograph_knowledge_graph.graphml"
    image_path = OUTPUT_DIR / "atmograph_knowledge_graph.png"

    nx.write_graphml(graph, graphml_path)
    save_graph_image(graph, image_path)

    print("\n===== BUILD COMPLETE =====")
    print(f"Entities/nodes: {graph.number_of_nodes()}")
    print(f"Relationships/edges: {graph.number_of_edges()}")
    print(f"GraphML saved: {graphml_path}")

    print("\nNodes:")
    for node, attributes in graph.nodes(data=True):
        print(f"- {node} ({attributes.get('entity_type', 'Unknown')})")

    print("\nRelationships:")
    for source, target, attributes in graph.edges(data=True):
        print(
            f"- {source} --{attributes.get('relationship', 'RELATED_TO')}--> {target}"
        )


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print(f"\nCould not build graph: {error}")