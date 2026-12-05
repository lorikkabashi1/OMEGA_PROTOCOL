"""
Demonstrim OMEGA PROTOCOL në një hartë të re (8 dhoma).
Kjo hartë është e ndryshme nga harta bazë A-F e main.py.
"""
from environment.graph import Graph
from environment.events import apply_event
from algorithms.dijkstra import dijkstra
from algorithms.astar import astar


def create_unseen_map():
    graph = Graph()

    rooms = {
        "P": (0, 0),
        "Q": (1, 0),
        "R": (0, 1),
        "S": (2, 0),
        "T": (1, 1),
        "U": (3, 0),
        "V": (2, 1),
        "W": (3, 1),
    }

    for room_id, position in rooms.items():
        room_type = "exit" if room_id == "W" else "normal"
        graph.add_room(room_id, room_type, position)

    corridors = [
        ("P", "Q", 2),
        ("P", "R", 4),
        ("Q", "S", 2),
        ("Q", "T", 3),
        ("R", "T", 1),
        ("S", "U", 3),
        ("T", "V", 2),
        ("U", "V", 2),
        ("V", "W", 2),
        ("S", "V", 5),
    ]

    for room1, room2, cost in corridors:
        graph.connect_rooms(room1, room2, cost)

    return graph


def print_route(label, result, has_expanded=False):
    if has_expanded:
        path, cost, expanded = result
        print(f"{label}:")
        print("  Rruga:", path)
        print("  Kostoja:", cost)
        print("  Nyjet e zgjeruara:", expanded)
    else:
        path, cost = result
        print(f"{label}:")
        print("  Rruga:", path)
        print("  Kostoja:", cost)


def main():
    graph = create_unseen_map()
    start, goal = "P", "W"

    print("=" * 58)
    print("OMEGA PROTOCOL - DEMONSTRIM NË HARTË TË RE")
    print("=" * 58)
    print("Dhoma:", ", ".join(graph.rooms.keys()))
    print("Nisja:", start, "| Dalja:", goal)

    dijkstra_result = dijkstra(graph, start, goal)
    astar_result = astar(graph, start, goal)

    print()
    print_route("DIJKSTRA", dijkstra_result)
    print_route("A*", astar_result, has_expanded=True)

    if dijkstra_result[1] == astar_result[1]:
        print("\nVERIFIKIM: Dijkstra dhe A* gjetën kosto të njëjtë.")
    else:
        print("\nKUJDES: algoritmet kthyen kosto të ndryshme.")

    print("\n--- NGJARJE DINAMIKE ---")
    event = {
        "type": "close_corridor",
        "room1": "T",
        "room2": "V"
    }
    print("Mbyllet korridori T-V.")
    event_ok = apply_event(graph, event)
    print("Ngjarja u aplikua:", event_ok)

    new_dijkstra = dijkstra(graph, start, goal)
    new_astar = astar(graph, start, goal)

    print("\nRiplanifikimi pas mbylljes:")
    print_route("DIJKSTRA - rruga e re", new_dijkstra)
    print_route("A* - rruga e re", new_astar, has_expanded=True)

    print("\nPërfundim: kjo provë përdor një topologji të re me 8 dhoma")
    print("dhe demonstron kërkimin fillestar dhe riplanifikimin pas ndryshimit.")
    print("=" * 58)


if __name__ == "__main__":
    main()
