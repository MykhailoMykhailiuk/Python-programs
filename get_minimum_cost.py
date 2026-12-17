def getMinimumCost(pixelIntensity):
    if not pixelIntensity or not pixelIntensity[0]:
        return 0

    n = len(pixelIntensity)
    m = len(pixelIntensity[0])
    total_cost = 0

    for j in range(m):
        prev = pixelIntensity[0][j]

        for i in range(1, n):
            curr = pixelIntensity[i][j]

            if curr <= prev:
                target = prev + 1
                total_cost += target - curr
                prev = target
            else:
                prev = curr

    return total_cost

print(getMinimumCost([[3, 2, 1], [5, 2, 4], [7, 3, 2]]))