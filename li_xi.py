def route_count(cells):
    # Số cách đi hết bản đồ cells ô, mỗi lượt tiến 1 ô hoặc 2 ô.
    # Bản đồ 0 ô: đã ở đích, có đúng 1 cách (không đi).
    # Số ô âm: 0 cách.
    if cells < 0:
        return 0

    if cells <= 1:
        return 1

    # prev2 = số cách cho bản đồ i - 2 ô
    # prev1 = số cách cho bản đồ i - 1 ô
    prev2, prev1 = 1, 1  # tương ứng bản đồ 0 ô và 1 ô

    for _ in range(2, cells + 1):
        prev2, prev1 = prev1, prev2 + prev1

    return prev1


for cells in (1, 2, 5, 10):
    print(f"Bản đồ {cells} ô:", route_count(cells), "cách đi")
print("Bản đồ 0 ô (đã ở đích):", route_count(0), "cách đi")
print("Bản đồ 40 ô:", route_count(40), "cách đi")
print("Bản đồ 80 ô:", route_count(80), "cách đi")