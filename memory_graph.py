
import networkx as nx
import matplotlib.pyplot as plt

from memory_engine import display_memories


def create_memory_graph():

    memories = display_memories()

    graph = nx.DiGraph()

    for memory in memories:

        entity = memory["entity"]
        attribute = memory["attribute"]
        value = memory["value"]
        status = memory["status"]

        graph.add_node(entity, node_type="entity")
        graph.add_node(attribute, node_type="attribute")

        graph.add_edge(entity, attribute)

        value_node = f"{attribute}: {value}"

        graph.add_node(
            value_node,
            node_type=status
        )

        graph.add_edge(attribute, value_node)

    return graph


def visualize_memory_graph():

    graph = create_memory_graph()

    if graph.number_of_nodes() == 0:
        print("No memories available to visualize.")
        return

    position = nx.spring_layout(graph, seed=42)

    node_colors = []

    for node in graph.nodes():

        node_type = graph.nodes[node].get("node_type")

        if node_type == "entity":
            node_colors.append("skyblue")
        elif node_type == "attribute":
            node_colors.append("orange")
        elif node_type == "active":
            node_colors.append("lightgreen")
        else:
            node_colors.append("lightcoral")

    plt.figure(figsize=(12, 8))

    nx.draw(
        graph,
        position,
        with_labels=True,
        node_color=node_colors,
        node_size=2800,
        font_size=9,
        font_weight="bold",
        arrows=True
    )

    plt.title("MemoryMesh AI - Memory Relationship Graph")

    plt.show()
