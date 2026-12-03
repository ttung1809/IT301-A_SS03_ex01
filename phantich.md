# Phân tích lỗi bài “Lì xì”

## 1. Liệt kê tay các cách đi

- Bản đồ 2 ô:
  - 1-1
  - 2
  => 2 cách.

- Bản đồ 3 ô:
  - 1-1-1
  - 1-2
  - 2-1
  => 3 cách.

- Bản đồ 4 ô:
  - 1-1-1-1
  - 1-1-2
  - 1-2-1
  - 2-1-1
  - 2-2
  => 5 cách.

Từ đó:
- `route_count(0)` phải bằng **1** vì người chơi đã ở đích, có đúng một cách là không đi lượt nào.
- `route_count(1)` phải bằng **1** vì chỉ có cách tiến 1 ô.

Trường hợp cơ sở hiện tại:

```python
if cells <= 1:
    return cells