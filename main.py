from environment.graph import Graph
from algorithms.dijkstra import dijkstra
from algorithms.astar import astar
from robots.robot import Robot
from algorithms.task_allocation import assign_tasks
from algorithms.coordination import plan_with_reservations
from algorithms.knapsack import knapsack
from enemies.enemy import Enemy
from algorithms.minimax import choose_safe_move, compare_minimax
from environment.events import apply_event
from environment.decisions import DecisionManager
from environment.knowledge import RobotKnowledge
from simulation.mission import run_integrated_mission

def create_alien_map():
    world = Graph()

    # Create rooms with coordinates
    world.add_room("A", "start", (0, 0))
    world.add_room("B", "normal", (2, 0))
    world.add_room("C", "danger", (0, 1))
    world.add_room("D", "normal", (1, 1))
    world.add_room("E", "artifact", (2, 1))
    world.add_room("F", "exit", (3, 1))

    # Connect rooms
    world.connect_rooms("A", "B", 2)
    world.connect_rooms("A", "C", 4)
    world.connect_rooms("B", "D", 3)
    world.connect_rooms("C", "D", 1)
    world.connect_rooms("D", "E", 2)
    world.connect_rooms("E", "F", 3)

    return world


if __name__ == "__main__":

    alien_map = create_alien_map()

    print("OMEGA PROTOCOL")
    print("Alien Megastructure Generated!")

    alien_map.display()

    # DIJKSTRA
    print("\n===== DIJKSTRA ALGORITHM =====")

    path, cost = dijkstra(alien_map, "A", "F")

    print("Optimal path:", path)
    print("Total travel cost:", cost)

    # A STAR
    print("\n===== A* ALGORITHM =====")

    astar_path, astar_cost, expanded = astar(
        alien_map, "A", "F"
    )

    print("Optimal path:", astar_path)
    print("Total travel cost:", astar_cost)
    print("Expanded nodes:", expanded)

    print("\n===== SIMULATION TEST COMPLETED =====")



        # ROBOT MOVEMENT TEST
    print("\n===== AUTONOMOUS ROBOT TEST =====")

    robot = Robot("OMEGA-01", "Scout", "A")

    robot.status()

    robot.move_to(alien_map, "B")
    robot.move_to(alien_map, "D")
    robot.move_to(alien_map, "E")

    robot.status()



    # MULTI-ROBOT ROLE TEST
    print("\n===== MULTI-ROBOT SYSTEM =====")

    scout = Robot("OMEGA-01", "Scout", "A")
    engineer = Robot("OMEGA-02", "Engineer", "B")
    carrier = Robot("OMEGA-03", "Carrier", "C")

    scout.status()
    engineer.status()
    carrier.status()

    # Scout explores nearby rooms
    scout.scan(alien_map)

    # Engineer repairs another robot
    scout.health = 50
    engineer.repair(scout)

    print("\n===== ROBOT TEAM TEST COMPLETED =====")



    # TASK ALLOCATION TEST
    print("\n===== MULTI-ROBOT TASK ALLOCATION =====")

    robots = [
        Robot("OMEGA-01", "Scout", "A"),
        Robot("OMEGA-02", "Engineer", "B"),
        Robot("OMEGA-03", "Carrier", "C")
    ]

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

    assignments = assign_tasks(
        robots,
        tasks,
        alien_map
    )

    for robot_id, assignment in assignments.items():
        print(f"\nRobot: {robot_id}")
        print("Assigned task:", assignment["task"])
        print("Destination:", assignment["target"])
        print("Planned route:", assignment["path"])
        print("Travel cost:", assignment["cost"])
        print("Assignment score:", assignment["score"])

    print("\n===== TASK ALLOCATION COMPLETED =====")




        # MULTI-ROBOT COORDINATION TEST
    print("\n===== MULTI-ROBOT COORDINATION =====")

    reservations = {
        "rooms": {},
        "edges": {}
    }

    # Two robots want to enter room D
    robot_1_schedule = plan_with_reservations(
        "OMEGA-02",
        ["B", "D"],
        reservations
    )

    robot_2_schedule = plan_with_reservations(
        "OMEGA-03",
        ["C", "D"],
        reservations
    )

    for robot_id, schedule in [
        ("OMEGA-02", robot_1_schedule),
        ("OMEGA-03", robot_2_schedule)
    ]:
        print(f"\nSchedule for {robot_id}:")

        if schedule is None:
            print("No safe route available!")
            continue

        for step in schedule:
            print(
                f"Time {step['time']}: "
                f"Room {step['room']} - {step['action']}"
            )

    print("\n===== COORDINATION TEST COMPLETED =====")


        # RESOURCE OPTIMIZATION TEST
    print("\n===== RESOURCE OPTIMIZATION - KNAPSACK =====")

    artifacts = [
        {"name": "Alien Crystal", "weight": 2, "value": 40},
        {"name": "Energy Core", "weight": 3, "value": 50},
        {"name": "Ancient Data", "weight": 1, "value": 30},
        {"name": "Plasma Device", "weight": 4, "value": 70}
    ]

    carrier_capacity = 5

    selected, total_weight, total_value = knapsack(
        artifacts,
        carrier_capacity
    )

    print("Carrier capacity:", carrier_capacity)
    print("\nSelected artifacts:")

    for artifact in selected:
        print(
            f"- {artifact['name']} | "
            f"Weight: {artifact['weight']} | "
            f"Value: {artifact['value']}"
        )

    print("\nTotal weight:", total_weight)
    print("Total value:", total_value)

    print("\n===== KNAPSACK TEST COMPLETED =====")


        # HOSTILE AI TEST
    print("\n===== HOSTILE AI SYSTEM =====")

    test_robot = Robot(
        "OMEGA-TEST",
        "Scout",
        "B",
        energy=100,
        health=100
    )

    alien_enemy = Enemy(
        enemy_id="ALIEN-01",
        start_room="C",
        patrol_route=["C", "D", "E"],
        detection_range=5,
        damage=20
    )

    print("Enemy starting position:", alien_enemy.position)
    print("Robot starting position:", test_robot.position)
    print("Robot health:", test_robot.health)

    print("\n--- Enemy Decision ---")

    decision = alien_enemy.take_turn(
        alien_map,
        [test_robot]
    )

    print("\nEnemy current position:", alien_enemy.position)
    print("Robot current health:", test_robot.health)

    print("\n===== HOSTILE AI TEST COMPLETED =====")


        # MINIMAX TEST
    print("\n===== MINIMAX DECISION SYSTEM =====")

    robot_room = "B"
    enemy_room = "C"

    best_move, score = choose_safe_move(
        alien_map,
        robot_room,
        enemy_room,
        depth=3
    )

    print("Robot current room:", robot_room)
    print("Enemy current room:", enemy_room)
    print("Recommended robot move:", best_move)
    print("Safety evaluation score:", score)

    print("\n===== MINIMAX TEST COMPLETED =====")


    # MINIMAX VS ALPHA-BETA COMPARISON
    print("\n===== MINIMAX VS ALPHA-BETA PRUNING =====")

    comparison_map = create_alien_map()

    results = compare_minimax(
        comparison_map,
        "B",
        "C",
        depth=3
    )

    print("\nSTANDARD MINIMAX:")
    print("Best move:", results["minimax"]["move"])
    print("Safety score:", results["minimax"]["score"])
    print("Nodes explored:", results["minimax"]["nodes"])

    print("\nMINIMAX WITH ALPHA-BETA PRUNING:")
    print("Best move:", results["alpha_beta"]["move"])
    print("Safety score:", results["alpha_beta"]["score"])
    print("Nodes explored:", results["alpha_beta"]["nodes"])

    reduction = (
        (results["minimax"]["nodes"] -
         results["alpha_beta"]["nodes"])
        / results["minimax"]["nodes"]
    ) * 100

    print(f"\nSearch-space reduction: {reduction:.2f}%")

    print("\n===== MINIMAX COMPARISON COMPLETED =====")




    # DYNAMIC EVENTS AND REPLANNING TEST
    print("\n===== DYNAMIC EVENTS SYSTEM =====")

    dynamic_map = create_alien_map()

    print("\nOriginal route from A to F:")

    original_path, original_cost = dijkstra(
        dynamic_map,
        "A",
        "F"
    )

    print("Original path:", original_path)
    print("Original cost:", original_cost)

    # Simulate a collapsed corridor
    collapse_event = {
        "type": "close_corridor",
        "room1": "A",
        "room2": "B"
    }

    apply_event(dynamic_map, collapse_event)

    print("\nRecalculating route after the event...")

    new_path, new_cost = dijkstra(
        dynamic_map,
        "A",
        "F"
    )

    print("New route:", new_path)
    print("New travel cost:", new_cost)

    if new_path is not None:
        print("REPLANNING: Alternative route found!")
    else:
        print("REPLANNING: No available route!")

    print("\n===== DYNAMIC EVENTS TEST COMPLETED =====")


        # PARTIAL OBSERVABILITY TEST
    print("\n===== PARTIAL OBSERVABILITY SYSTEM =====")

    exploration_map = create_alien_map()
    scout_knowledge = RobotKnowledge("A")

    print("\nInitial robot knowledge:")
    scout_knowledge.display()

    print("\nScout explores room A:")
    discovered = scout_knowledge.explore(exploration_map, "A")
    print("Newly discovered rooms:", discovered)
    scout_knowledge.display()

    print("\nScout moves to room B and explores:")
    discovered = scout_knowledge.explore(exploration_map, "B")
    print("Newly discovered rooms:", discovered)
    scout_knowledge.display()

    # PATHFINDING WITH PARTIAL KNOWLEDGE
    print("\n===== PATHFINDING WITH PARTIAL KNOWLEDGE =====")

    known_graph = scout_knowledge.to_graph()

    print("Rooms in known graph:", list(known_graph.rooms.keys()))
    print("Connections:", known_graph.edges)

    print("\nRoute to known room D:")
    path, cost = dijkstra(known_graph, "A", "D")
    print("Path:", path)
    print("Cost:", cost)

    print("\nChecking unknown room F:")
    if "F" not in known_graph.rooms:
        print("Room F is unknown. Robot cannot plan a route to it.")

    print("\n===== PARTIAL KNOWLEDGE PATHFINDING COMPLETED =====")


        # IRREVERSIBLE DECISIONS TEST
    print("\n===== IRREVERSIBLE DECISIONS SYSTEM =====")

    decision_map = create_alien_map()
    decision_manager = DecisionManager()

    print("\nOriginal corridor A-B cost:")
    print(decision_map.get_cost("A", "B"))

    print("\nRobot decides to permanently seal corridor A-B:")
    decision_manager.seal_corridor(decision_map, "A", "B")

    print("\nAttempting to reopen corridor A-B:")
    decision_manager.reopen_corridor(decision_map, "A", "B", 2)

    print("\nFinal corridor A-B status:")
    print(decision_map.get_cost("A", "B"))

    decision_manager.display_history()

    print("\n===== IRREVERSIBLE DECISIONS TEST COMPLETED =====")




   
    # 2D VISUALIZATION TEST
    print("\n===== OMEGA PROTOCOL 2D SIMULATION =====")

    from simulation.visualization import Visualization

    visual_map = create_alien_map()

    # Create robots
    visual_robots = [
        Robot("OMEGA-01", "Scout", "A"),
        Robot("OMEGA-02", "Engineer", "B"),
        Robot("OMEGA-03", "Carrier", "C")
    ]

    # Create enemy
    visual_enemies = [
        Enemy(
            "ALIEN-01",
            "F",
            ["F", "E", "D", "C", "A"]
        )
    ]

    # Start visualization
    visualizer = Visualization()

    visualizer.run(
        visual_map,
        visual_robots,
        visual_enemies
    )
