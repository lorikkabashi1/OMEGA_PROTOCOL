from environment.knowledge import RobotKnowledge



class Robot:
    ROLE_CONFIG = {
        "Scout": {
            "sensor_range": 2,
            "cargo_capacity": 1,
            "repair_power": 0
        },
        "Engineer": {
            "sensor_range": 1,
            "cargo_capacity": 2,
            "repair_power": 30
        },
        "Carrier": {
            "sensor_range": 1,
            "cargo_capacity": 5,
            "repair_power": 0
        }
    }

    def __init__(
        self, robot_id, role, start_room,
        energy=100, health=100
    ):
        if role not in self.ROLE_CONFIG:
            raise ValueError("Unknown robot role!")

        self.robot_id = robot_id
        self.role = role
        self.position = start_room

        self.energy = energy
        self.health = health

        self.visited_rooms = [start_room]
        self.artifacts = []

        self.sensor_range = self.ROLE_CONFIG[role]["sensor_range"]
        self.cargo_capacity = self.ROLE_CONFIG[role]["cargo_capacity"]
        self.repair_power = self.ROLE_CONFIG[role]["repair_power"]
        self.knowledge = RobotKnowledge(start_room)

    
    def move_to(self, graph, destination):
        if self.health <= 0:
            print(f"{self.robot_id} is disabled and cannot move!")
            return False

        # Explore the current room if it has not been explored yet
        if self.position not in self.knowledge.explored_rooms:
            self.scan(graph)

        # Check whether the destination is known
        known_neighbors = self.knowledge.known_edges.get(
            self.position, {}
        )

        if destination not in known_neighbors:
            print(f"{destination} is unknown or not discovered!")
            return False

        # Check whether the corridor still exists in the real graph
        cost = graph.get_cost(self.position, destination)

        if cost is None:
            print("Corridor is no longer available!")
            return False

        # Check available energy
        if self.energy < cost:
            print("Not enough energy!")
            return False

        # Execute movement
        self.energy -= cost
        self.position = destination

        if destination not in self.visited_rooms:
            self.visited_rooms.append(destination)

        print(
            f"{self.robot_id} moved to {destination}. "
            f"Energy remaining: {self.energy}"
        )

        # Discover the new surroundings
        self.scan(graph)

        return True


    def scan(self, graph):
        discovered = self.knowledge.explore(
            graph,
            self.position,
            self.sensor_range
        )

        print(f"\n{self.robot_id} scanned room {self.position}")
        print(f"Newly discovered rooms: {discovered}")
        print(f"Known rooms: {list(self.knowledge.known_rooms.keys())}")

        return discovered
    
   
    def repair(self, target_robot):
        # Only Engineer can repair
        if self.repair_power <= 0:
            print(f"{self.robot_id}: Cannot repair!")
            return False

        # Disabled Engineer cannot repair
        if self.health <= 0:
            print(f"{self.robot_id} is disabled and cannot repair!")
            return False

        # Cannot repair itself
        if self.robot_id == target_robot.robot_id:
            print("A robot cannot repair itself!")
            return False

        # Target must need repair
        if target_robot.health >= 100:
            print("Target robot does not need repair!")
            return False

        # Restore health
        target_robot.health = min(
            100,
            target_robot.health + self.repair_power
        )

        print(
            f"{self.robot_id} repaired {target_robot.robot_id}. "
            f"Target health: {target_robot.health}"
        )

        return True


    def status(self):
        print("\n===== ROBOT STATUS =====")
        print("Robot ID:", self.robot_id)
        print("Role:", self.role)
        print("Position:", self.position)
        print("Energy:", self.energy)
        print("Health:", self.health)
        print("Sensor range:", self.sensor_range)
        print("Cargo capacity:", self.cargo_capacity)
        print("Repair power:", self.repair_power)
        print("Visited rooms:", self.visited_rooms)
        print("========================")
