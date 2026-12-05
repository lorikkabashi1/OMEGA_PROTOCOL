class Graph:
    def __init__(self):
        self.rooms = {}
        self.edges = {}
        self.sealed_corridors = set()

    def add_room(self, room_id, room_type="normal", position=None):
        if room_id not in self.rooms:
            self.rooms[room_id] = {
                "type": room_type,
                "discovered": False,
                "position": position
            }
            self.edges[room_id] = {}

    def connect_rooms(self, room1, room2, cost=1):
        if room1 not in self.rooms or room2 not in self.rooms:
            raise ValueError("Room does not exist!")

        if room1 == room2:
            raise ValueError("A room cannot connect to itself!")

        if cost <= 0:
            raise ValueError("Travel cost must be positive!")

        self.edges[room1][room2] = cost
        self.edges[room2][room1] = cost

    def get_neighbors(self, room_id):
        if room_id not in self.edges:
            return {}

        return self.edges[room_id]

    def get_cost(self, room1, room2):
        return self.edges.get(room1, {}).get(room2)

    def display(self):
        print("\n===== ALIEN MEGASTRUCTURE MAP =====")

        for room, neighbors in self.edges.items():
            print(f"Room {room}: {neighbors}")

        print("===================================")
