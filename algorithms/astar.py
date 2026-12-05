import heapq


def heuristic(graph, room, goal):
    position1 = graph.rooms[room]["position"]
    position2 = graph.rooms[goal]["position"]

    if position1 is None or position2 is None:
        raise ValueError("Every room needs coordinates for A*.")

    # Manhattan distance
    return (
        abs(position1[0] - position2[0])
        + abs(position1[1] - position2[1])
    )


def astar(graph, start, goal):
    if start not in graph.rooms or goal not in graph.rooms:
        raise ValueError("Start or goal room does not exist!")

    distances = {room: float("inf") for room in graph.rooms}
    distances[start] = 0

    previous = {}
    priority_queue = [
        (heuristic(graph, start, goal), 0, start)
    ]

    visited = set()
    expanded_nodes = 0

    while priority_queue:
        estimated_total, current_cost, current_room = (
            heapq.heappop(priority_queue)
        )

        if current_room in visited:
            continue

        visited.add(current_room)
        expanded_nodes += 1

        if current_room == goal:
            break

        for neighbor, edge_cost in graph.get_neighbors(current_room).items():
            new_cost = current_cost + edge_cost

            if new_cost < distances[neighbor]:
                distances[neighbor] = new_cost
                previous[neighbor] = current_room

                estimated_cost = (
                    new_cost + heuristic(graph, neighbor, goal)
                )

                heapq.heappush(
                    priority_queue,
                    (estimated_cost, new_cost, neighbor)
                )

    if distances[goal] == float("inf"):
        return None, float("inf"), expanded_nodes

    path = []
    current = goal

    while current in previous:
        path.append(current)
        current = previous[current]

    path.append(start)
    path.reverse()

    return path, distances[goal], expanded_nodes
