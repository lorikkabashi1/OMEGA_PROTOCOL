from algorithms.task_allocation import assign_tasks
from algorithms.coordination import plan_with_reservations
from algorithms.astar import astar
from algorithms.knapsack import knapsack
from algorithms.minimax import choose_safe_move
from algorithms.dijkstra import dijkstra
from environment.events import apply_event
from environment.graph import Graph
from robots.robot import Robot
from enemies.enemy import Enemy


def copy_graph(original):
    new_graph = Graph()

    for room, data in original.rooms.items():
        new_graph.add_room(
            room,
            data["type"],
            data["position"]
        )

    for room1, neighbors in original.edges.items():
        for room2, cost in neighbors.items():
            if room1 < room2:
                new_graph.connect_rooms(room1, room2, cost)

    return new_graph


def run_integrated_mission(graph):

    print("\n" + "=" * 50)
    print(" OMEGA PROTOCOL - INTEGRATED AUTONOMOUS MISSION")
    print("=" * 50)

    # 1. CREATE ROBOT TEAM
    robots = [
        Robot("OMEGA-01", "Scout", "A"),
        Robot("OMEGA-02", "Engineer", "B"),
        Robot("OMEGA-03", "Carrier", "C")
    ]

    # 2. TASK ALLOCATION
    print("\n===== 1. AUTONOMOUS TASK ALLOCATION =====")

    tasks = [
        {
            "id": "EXPLORE-D",
            "target": "D",
            "required_role": "Scout",
            "reward": 50
        },
        {
            "id": "REPAIR-B",
            "target": "B",
            "required_role": "Engineer",
            "reward": 40
        },
        {
            "id": "RECOVER-E",
            "target": "E",
            "required_role": "Carrier",
            "reward": 100
        }
    ]

    assignments = assign_tasks(robots, tasks, graph)

    for robot_id, assignment in assignments.items():
        print(f"\nRobot: {robot_id}")
        print("Assigned task:", assignment["task"])
        print("Target:", assignment["target"])
        print("Route:", assignment["path"])
        print("Travel cost:", assignment["cost"])

    # 3. MULTI-ROBOT COORDINATION
    print("\n===== 2. MULTI-ROBOT COORDINATION =====")

    reservations = {
        "rooms": {},
        "edges": {}
    }

    for robot_id, assignment in assignments.items():
        schedule = plan_with_reservations(
            robot_id,
            assignment["path"],
            reservations
        )

        print(f"\nSchedule for {robot_id}:")

        if schedule is None:
            print("No safe schedule available!")
            continue

        for step in schedule:
            print(
                f"Time {step['time']}: "
                f"Room {step['room']} - {step['action']}"
            )

    # 4. A* NAVIGATION
    print("\n===== 3. A* AUTONOMOUS NAVIGATION =====")

    path, cost, expanded = astar(graph, "A", "F")

    print("Recommended route:", path)
    print("Travel cost:", cost)
    print("Expanded nodes:", expanded)

    # 5. RESOURCE OPTIMIZATION
    print("\n===== 4. RESOURCE OPTIMIZATION =====")

    artifacts = [
        {"name": "Alien Crystal", "weight": 2, "value": 40},
        {"name": "Energy Core", "weight": 3, "value": 50},
        {"name": "Ancient Data", "weight": 1, "value": 30},
        {"name": "Plasma Device", "weight": 4, "value": 70}
    ]

    selected, total_weight, total_value = knapsack(
        artifacts,
        robots[2].cargo_capacity
    )

    print("Carrier capacity:", robots[2].cargo_capacity)

    for artifact in selected:
        print("Selected:", artifact["name"])

    print("Total weight:", total_weight)
    print("Total value:", total_value)

    # 6. HOSTILE AI
    print("\n===== 5. HOSTILE AI RESPONSE =====")

    enemy_robot = Robot(
        "OMEGA-TEST",
        "Scout",
        "B"
    )

    enemy = Enemy(
        "ALIEN-01",
        "C",
        ["C", "D", "E"],
        detection_range=5,
        damage=20
    )

    decision = enemy.take_turn(graph, [enemy_robot])

    print("Enemy decision:", decision["action"])
    print("Enemy position:", enemy.position)
    print("Robot health:", enemy_robot.health)

    # 7. MINIMAX DECISION
    print("\n===== 6. MINIMAX SAFETY DECISION =====")

    best_move, safety_score = choose_safe_move(
        graph,
        "B",
        "C",
        depth=3
    )

    print("Robot position:", "B")
    print("Enemy position:", "C")
    print("Recommended move:", best_move)
    print("Safety score:", safety_score)

    # 8. DYNAMIC EVENTS AND REPLANNING
    print("\n===== 7. DYNAMIC EVENT AND REPLANNING =====")

    dynamic_graph = copy_graph(graph)

    original_path, original_cost = dijkstra(
        dynamic_graph,
        "A",
        "F"
    )

    print("Original route:", original_path)
    print("Original cost:", original_cost)

    event = {
        "type": "close_corridor",
        "room1": "A",
        "room2": "B"
    }

    apply_event(dynamic_graph, event)

    new_path, new_cost = dijkstra(
        dynamic_graph,
        "A",
        "F"
    )

    print("New route:", new_path)
    print("New cost:", new_cost)

    if new_path is not None:
        print("Alternative route successfully calculated!")
    else:
        print("No alternative route available!")

    print("\n" + "=" * 50)
    print(" INTEGRATED MISSION DEMONSTRATION COMPLETED")
    print("=" * 50)
