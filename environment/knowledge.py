class RobotKnowledge:
    def __init__(self, start_room):
        self.known_rooms = {}
        self.known_edges = {}
        self.explored_rooms = set()

        self.discover_room(
            start_room,
            "unknown",
            None
        )

    
    def discover_room(self, room_id, room_type, position):
        if room_id not in self.known_rooms:
            self.known_rooms[room_id] = {
                "type": room_type,
                "position": position
            }
            self.known_edges[room_id] = {}
        else:
            self.known_rooms[room_id]["type"] = room_type
            self.known_rooms[room_id]["position"] = position


    def discover_corridor(self, room1, room2, cost):
        if room1 not in self.known_rooms:
            self.discover_room(room1, "unknown", None)

        if room2 not in self.known_rooms:
            self.discover_room(room2, "unknown", None)

        self.known_edges[room1][room2] = cost
        self.known_edges[room2][room1] = cost

    
    
    def explore(self, real_graph, room_id, sensor_range=1):
        if room_id not in real_graph.rooms:
            return []

        if sensor_range < 1:
            raise ValueError("Sensor range must be at least 1!")

        from collections import deque

        queue = deque([(room_id, 0)])
        visited = {room_id}
        newly_discovered = []

        while queue:
            current_room, distance = queue.popleft()

            room_data = real_graph.rooms[current_room]

            self.discover_room(
                current_room,
                room_data["type"],
                room_data["position"]
            )

            if distance == 0:
                self.explored_rooms.add(current_room)

            if distance >= sensor_range:
                continue

            for neighbor, cost in real_graph.get_neighbors(current_room).items():

                if neighbor not in self.known_rooms:
                    neighbor_data = real_graph.rooms[neighbor]

                    self.discover_room(
                        neighbor,
                        neighbor_data["type"],
                        neighbor_data["position"]
                    )

                    newly_discovered.append(neighbor)

                self.discover_corridor(
                    current_room,
                    neighbor,
                    cost
                )

                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append((neighbor, distance + 1))

        return newly_discovered


    def to_graph(self):
        from environment.graph import Graph

        known_graph = Graph()

        # Add only rooms discovered by the robot
        for room_id, data in self.known_rooms.items():
            known_graph.add_room(
                room_id,
                data["type"],
                data["position"]
            )

        # Add only discovered corridors
        for room1, neighbors in self.known_edges.items():
            for room2, cost in neighbors.items():
                if room1 < room2:
                    known_graph.connect_rooms(room1, room2, cost)

        return known_graph

    def display(self):
        print("\n===== ROBOT KNOWLEDGE =====")
        print("Known rooms:", list(self.known_rooms.keys()))
        print("Explored rooms:", list(self.explored_rooms))

        for room, neighbors in self.known_edges.items():
            print(f"Known connections from {room}: {neighbors}")

        print("===========================")


    
