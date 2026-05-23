import heapq

def min_cost_connect_cables(cables: list[int]) -> int:
    if len(cables) <= 1:
        return 0

    heap = cables[:]
    heapq.heapify(heap)

    total_cost = 0
    while len(heap) > 1:
        first = heapq.heappop(heap)
        second = heapq.heappop(heap)
        cost = first + second
        total_cost += cost
        heapq.heappush(heap, cost)

    return total_cost


if __name__ == "__main__":
    cables = [4, 3, 2, 6]
    print(f"Кабелі: {cables}")
    print(f"Мінімальні загальні витрати: {min_cost_connect_cables(cables)}")

    cables2 = [1, 2, 3, 4, 5]
    print(f"\nКабелі: {cables2}")
    print(f"Мінімальні загальні витрати: {min_cost_connect_cables(cables2)}")

    cables3 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    print(f"\nКабелі: {cables3}")
    print(f"Мінімальні загальні витрати: {min_cost_connect_cables(cables3)}")
