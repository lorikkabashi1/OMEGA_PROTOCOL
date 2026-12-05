def apply_event(graph, event):
    event_type = event["type"]

    if event_type == "close_corridor":
        room1 = event["room1"]
        room2 = event["room2"]

        if graph.get_cost(room1, room2) is None:
            print("Corridor does not exist!")
            return False

        del graph.edges[room1][room2]
        del graph.edges[room2][room1]

        print(f"EVENT: Corridor {room1}-{room2} collapsed!")
        return True

    elif event_type == "open_corridor":
        room1 = event["room1"]
        room2 = event["room2"]
        cost = event.get("cost", 1)

        graph.connect_rooms(room1, room2, cost)

        print(f"EVENT: Corridor {room1}-{room2} reopened!")
        return True

    elif event_type == "increase_cost":
        room1 = event["room1"]
        room2 = event["room2"]
        extra_cost = event["extra_cost"]

        current_cost = graph.get_cost(room1, room2)

        if current_cost is None:
            print("Corridor does not exist!")
            return False

        if extra_cost <= 0:
            print("Extra cost must be positive!")
            return False

        new_cost = current_cost + extra_cost

        graph.edges[room1][room2] = new_cost
        graph.edges[room2][room1] = new_cost

        print(
            f"EVENT: Corridor {room1}-{room2} "
            f"travel cost increased to {new_cost}!"
        )
        return True

    else:
        print("Unknown event type!")
        return False
