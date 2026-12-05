from algorithms.dijkstra import dijkstra


def assign_tasks(robots, tasks, graph):
    assignments = {}
    available_robots = list(robots)
    available_tasks = list(tasks)

    candidates = []

    # Calculate the suitability of each robot for each task
    for robot in available_robots:
        for task in available_tasks:

            # Check whether the robot has the required role
            if robot.role != task["required_role"]:
                continue

            path, cost = dijkstra(
                graph,
                robot.position,
                task["target"]
            )

            if path is None or robot.energy < cost:
                continue

            # Higher reward and lower travel cost give a better score
            score = task["reward"] / (cost + 1)

            candidates.append({
                "robot": robot,
                "task": task,
                "path": path,
                "cost": cost,
                "score": score
            })

    # Highest scoring assignments are considered first
    candidates.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    assigned_robots = set()
    assigned_tasks = set()

    # Greedy assignment: one task per robot and one robot per task
    for candidate in candidates:
        robot = candidate["robot"]
        task = candidate["task"]

        if robot.robot_id in assigned_robots:
            continue

        if task["id"] in assigned_tasks:
            continue

        assignments[robot.robot_id] = {
            "task": task["id"],
            "target": task["target"],
            "path": candidate["path"],
            "cost": candidate["cost"],
            "score": round(candidate["score"], 2)
        }

        assigned_robots.add(robot.robot_id)
        assigned_tasks.add(task["id"])

    return assignments
