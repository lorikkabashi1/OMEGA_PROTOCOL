from algorithms.dijkstra import dijkstra


class Enemy:
    def __init__(
        self,
        enemy_id,
        start_room,
        patrol_route,
        detection_range=5,
        damage=20
    ):
        self.enemy_id = enemy_id
        self.position = start_room
        self.patrol_route = patrol_route
        self.patrol_index = 0
        self.detection_range = detection_range
        self.damage = damage

    def decide_action(self, graph, robots):
        closest_robot = None
        shortest_path = None
        shortest_cost = float("inf")

        # Find the closest detectable robot
        for robot in robots:
            if robot.health <= 0:
                continue

            path, cost = dijkstra(
                graph,
                self.position,
                robot.position
            )

            if path is None:
                continue

            if cost <= self.detection_range and cost < shortest_cost:
                closest_robot = robot
                shortest_path = path
                shortest_cost = cost

        # Chase or attack the closest robot
        if closest_robot is not None:
            if self.position == closest_robot.position:
                return {
                    "action": "ATTACK",
                    "target": closest_robot
                }

            return {
                "action": "CHASE",
                "target": closest_robot,
                "next_room": shortest_path[1]
            }

        # No robot detected: continue patrolling
        if len(self.patrol_route) > 1:
            next_index = (
                self.patrol_index + 1
            ) % len(self.patrol_route)

            next_room = self.patrol_route[next_index]

            if next_room in graph.get_neighbors(self.position):
                return {
                    "action": "PATROL",
                    "next_room": next_room,
                    "patrol_index": next_index
                }

        return {"action": "WAIT"}

    def take_turn(self, graph, robots):
        decision = self.decide_action(graph, robots)
        action = decision["action"]

        if action == "ATTACK":
            target = decision["target"]

            target.health = max(
                0,
                target.health - self.damage
            )

            print(
                f"{self.enemy_id} attacked "
                f"{target.robot_id}! "
                f"Health remaining: {target.health}"
            )

        elif action in ("CHASE", "PATROL"):
            next_room = decision["next_room"]

            if next_room not in graph.get_neighbors(self.position):
                print(f"{self.enemy_id}: Movement blocked!")
                return decision

            old_position = self.position
            self.position = next_room

            if action == "PATROL":
                self.patrol_index = decision["patrol_index"]

            print(
                f"{self.enemy_id}: {action} "
                f"from {old_position} to {next_room}"
            )

        else:
            print(f"{self.enemy_id}: Waiting...")

        return decision
