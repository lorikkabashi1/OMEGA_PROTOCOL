def knapsack(artifacts, capacity):
    if capacity < 0:
        raise ValueError("Capacity cannot be negative!")

    for artifact in artifacts:
        if artifact["weight"] <= 0 or artifact["value"] < 0:
            raise ValueError("Invalid artifact weight or value!")

    n = len(artifacts)

    # Create the Dynamic Programming table
    dp = [[0 for _ in range(capacity + 1)]
          for _ in range(n + 1)]

    # Fill the DP table
    for i in range(1, n + 1):
        weight = artifacts[i - 1]["weight"]
        value = artifacts[i - 1]["value"]

        for current_capacity in range(capacity + 1):

            # Option 1: Do not take the artifact
            dp[i][current_capacity] = dp[i - 1][current_capacity]

            # Option 2: Take the artifact if it fits
            if weight <= current_capacity:
                new_value = (
                    value +
                    dp[i - 1][current_capacity - weight]
                )

                dp[i][current_capacity] = max(
                    dp[i][current_capacity],
                    new_value
                )

    # Recover the selected artifacts
    selected = []
    remaining_capacity = capacity

    for i in range(n, 0, -1):
        if dp[i][remaining_capacity] != dp[i - 1][remaining_capacity]:
            artifact = artifacts[i - 1]
            selected.append(artifact)
            remaining_capacity -= artifact["weight"]

    selected.reverse()

    total_weight = sum(item["weight"] for item in selected)
    total_value = sum(item["value"] for item in selected)

    return selected, total_weight, total_value
