def plan_with_reservations(robot_id, path, reservations, max_time=50):
    if not path:
        return None

    steps = []
    current_room = path[0]
    current_time = 0

    # Ensure reservation dictionaries exist
    reservations.setdefault("rooms", {})
    reservations.setdefault("edges", {})

    # Reserve starting room
    start_users = reservations["rooms"].get(
        (current_room, 0), set()
    )

    if any(user != robot_id for user in start_users):
        return None

    reservations["rooms"].setdefault(
        (current_room, 0), set()
    ).add(robot_id)

    steps.append({
        "time": 0,
        "room": current_room,
        "action": "START"
    })

    for next_room in path[1:]:
        moved = False

        while current_time < max_time:
            arrival_time = current_time + 1

            # Check destination room
            room_users = reservations["rooms"].get(
                (next_room, arrival_time), set()
            )

            # Check current room at arrival time
            current_users = reservations["rooms"].get(
                (current_room, arrival_time), set()
            )

            # Check corridor in both directions
            forward_edge = (
                current_room, next_room, current_time
            )

            reverse_edge = (
                next_room, current_room, current_time
            )

            forward_users = reservations["edges"].get(
                forward_edge, set()
            )

            reverse_users = reservations["edges"].get(
                reverse_edge, set()
            )

            room_conflict = any(
                user != robot_id for user in room_users
            )

            current_room_conflict = any(
                user != robot_id for user in current_users
            )

            edge_conflict = (
                any(user != robot_id for user in forward_users)
                or any(user != robot_id for user in reverse_users)
            )

            if (
                not room_conflict
                and not current_room_conflict
                and not edge_conflict
            ):
                current_time = arrival_time

                reservations["rooms"].setdefault(
                    (next_room, current_time), set()
                ).add(robot_id)

                reservations["edges"].setdefault(
                    forward_edge, set()
                ).add(robot_id)

                current_room = next_room

                steps.append({
                    "time": current_time,
                    "room": current_room,
                    "action": "MOVE"
                })

                moved = True
                break

            # Wait in current room if possible
            waiting_users = reservations["rooms"].get(
                (current_room, arrival_time), set()
            )

            if any(user != robot_id for user in waiting_users):
                return None

            current_time = arrival_time

            reservations["rooms"].setdefault(
                (current_room, current_time), set()
            ).add(robot_id)

            steps.append({
                "time": current_time,
                "room": current_room,
                "action": "WAIT"
            })

        if not moved:
            return None

    return steps
