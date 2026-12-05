import time
import tracemalloc
import gc

from environment.graph import Graph
from algorithms.dijkstra import dijkstra
from algorithms.astar import astar


def create_grid_map(size):
    """
    Creates a grid graph with size x size rooms.
    """

    graph = Graph()

    for row in range(size):
        for col in range(size):
            room = f"R_{row}_{col}"

            graph.add_room(
                room,
                "normal",
                (col, row)
            )

    for row in range(size):
        for col in range(size):
            current = f"R_{row}_{col}"

            if col + 1 < size:
                right = f"R_{row}_{col + 1}"
                graph.connect_rooms(current, right, 1)

            if row + 1 < size:
                bottom = f"R_{row + 1}_{col}"
                graph.connect_rooms(current, bottom, 1)

    return graph


def measure_dijkstra(graph, start, goal):
    gc.collect()
    tracemalloc.start()

    start_time = time.perf_counter()

    stats = {"nodes": 0}

    path, cost = dijkstra(
        graph,
        start,
        goal,
        stats
    )

    execution_time = time.perf_counter() - start_time

    current_memory, peak_memory = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    return {
        "nodes": stats["nodes"],
        "path": path,
        "cost": cost,
        "time_ms": execution_time * 1000,
        "memory_kb": peak_memory / 1024
    }


def measure_astar(graph, start, goal):
    gc.collect()
    tracemalloc.start()

    start_time = time.perf_counter()

    path, cost, expanded_nodes = astar(
        graph,
        start,
       
        goal,
    )

    execution_time = time.perf_counter() - start_time

    current_memory, peak_memory = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    return {
        "path": path,
        "cost": cost,
        "nodes": expanded_nodes,
        "time_ms": execution_time * 1000,
        "memory_kb": peak_memory / 1024
    }


def run_benchmarks():

    print("\n==========================================")
    print(" OMEGA PROTOCOL - PERFORMANCE BENCHMARK")
    print("==========================================")

    test_sizes = [10, 32, 100]

    for size in test_sizes:

        print(f"\n===== MAP SIZE: {size} x {size} =====")

        graph = create_grid_map(size)

        start = "R_0_0"
        goal = f"R_{size - 1}_0"

        print("Total rooms:", len(graph.rooms))

        # Run Dijkstra
        dijkstra_result = measure_dijkstra(
            graph, start, goal
        )

        # Run A*
        astar_result = measure_astar(
            graph, start, goal
        )

        print("\nDIJKSTRA:")
        print(f"Path cost: {dijkstra_result['cost']}")
        print(f"Execution time: {dijkstra_result['time_ms']:.3f} ms")
        print(f"Peak memory: {dijkstra_result['memory_kb']:.2f} KB")
        print(f"Expanded nodes: {dijkstra_result['nodes']}")

        print("\nA*:")
        print(f"Path cost: {astar_result['cost']}")
        print(f"Execution time: {astar_result['time_ms']:.3f} ms")
        print(f"Peak memory: {astar_result['memory_kb']:.2f} KB")
        print(f"Expanded nodes: {astar_result['nodes']}")

        # Correctness comparison
        if (
            dijkstra_result["path"] is not None
            and astar_result["path"] is not None
            and dijkstra_result["cost"] == astar_result["cost"]
        ):
            print("\nCORRECTNESS: PASSED")
        else:
            print("\nCORRECTNESS: FAILED")

    print("\n==========================================")
    print(" BENCHMARK COMPLETED")
    print("==========================================")


if __name__ == "__main__":
    run_benchmarks()
