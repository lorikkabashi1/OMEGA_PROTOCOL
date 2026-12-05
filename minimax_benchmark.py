import time
import tracemalloc
import gc

from benchmark import create_grid_map
from algorithms.minimax import minimax, minimax_alpha_beta


def measure_algorithm(function, graph, start, enemy, depth):
    gc.collect()
    tracemalloc.start()

    stats = {"nodes": 0}

    start_time = time.perf_counter()

    score, move = function(
        graph,
        start,
        enemy,
        depth,
        True,
        stats=stats
    )

    execution_time = time.perf_counter() - start_time

    current_memory, peak_memory = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    return {
        "score": score,
        "move": move,
        "nodes": stats["nodes"],
        "time_ms": execution_time * 1000,
        "memory_kb": peak_memory / 1024
    }


def run_minimax_benchmark():

    print("\n==========================================")
    print(" OMEGA PROTOCOL - MINIMAX BENCHMARK")
    print("==========================================")

    graph = create_grid_map(5)

    robot_start = "R_0_0"
    enemy_start = "R_4_4"

    print("Total rooms:", len(graph.rooms))
    print("Robot position:", robot_start)
    print("Enemy position:", enemy_start)

    depths = [2, 3, 4, 5]

    for depth in depths:

        print(f"\n===== SEARCH DEPTH: {depth} =====")

        # Standard Minimax
        standard = measure_algorithm(
            minimax,
            graph,
            robot_start,
            enemy_start,
            depth
        )

        # Alpha-Beta Pruning
        alpha_beta = measure_algorithm(
            minimax_alpha_beta,
            graph,
            robot_start,
            enemy_start,
            depth
        )

        print("\nSTANDARD MINIMAX:")
        print("Best move:", standard["move"])
        print("Safety score:", standard["score"])
        print("Nodes explored:", standard["nodes"])
        print(f"Execution time: {standard['time_ms']:.3f} ms")
        print(f"Peak memory: {standard['memory_kb']:.2f} KB")

        print("\nMINIMAX WITH ALPHA-BETA:")
        print("Best move:", alpha_beta["move"])
        print("Safety score:", alpha_beta["score"])
        print("Nodes explored:", alpha_beta["nodes"])
        print(f"Execution time: {alpha_beta['time_ms']:.3f} ms")
        print(f"Peak memory: {alpha_beta['memory_kb']:.2f} KB")

        # Calculate search-space reduction
        if standard["nodes"] > 0:
            reduction = (
                (standard["nodes"] - alpha_beta["nodes"])
                / standard["nodes"]
            ) * 100
        else:
            reduction = 0

        print(f"\nSearch-space reduction: {reduction:.2f}%")

        # Correctness comparison
        if standard["score"] == alpha_beta["score"]:
            print("CORRECTNESS: PASSED")
        else:
            print("CORRECTNESS: FAILED")

    print("\n==========================================")
    print(" MINIMAX BENCHMARK COMPLETED")
    print("==========================================")


if __name__ == "__main__":
    run_minimax_benchmark()
