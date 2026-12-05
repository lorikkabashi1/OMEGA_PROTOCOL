import heapq


def dijkstra(graph, start, goal, stats=None):
    if stats is not None:
        stats["nodes"] = 0

    if start not in graph.rooms or goal not in graph.rooms:
        return None, float("inf")

    distances = {
        room: float("inf")
        for room in graph.rooms
    }
    distances[start] = 0

    previous = {}
    priority_queue = [(0, start)]
    visited = set()

    while priority_queue:
        current_cost, current_room = heapq.heappop(
            priority_queue
        )

        if current_room in visited:
            continue

        visited.add(current_room)

        if stats is not None:
            stats["nodes"] += 1

        if current_room == goal:
            break

        for neighbor, cost in graph.get_neighbors(current_room).items():
            new_cost = current_cost + cost

            if new_cost < distances[neighbor]:
                distances[neighbor] = new_cost
                previous[neighbor] = current_room

                heapq.heappush(
                    priority_queue,
                    (new_cost, neighbor)
                )

    if distances[goal] == float("inf"):
        return None, float("inf")

    path = []
    current = goal

    while current in previous:
        path.append(current)
        current = previous[current]

    path.append(start)
    path.reverse()

    return path, distances[goal]
