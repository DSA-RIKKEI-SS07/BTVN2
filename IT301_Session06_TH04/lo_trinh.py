"""Module xử lý nghiệp vụ quản lý và sắp xếp lộ trình giao hàng Ahamove (in-place)."""


def make_route():
    """Trả về danh sách 5 điểm dừng mẫu ban đầu (Có sẵn)."""
    return [
        "Kho Quận 1",
        "Chợ Bến Thành",
        "Nhà thờ Đức Bà",
        "Landmark 81",
        "Thảo Điền",
    ]


def check_name(name):
    """Kiểm tra tên điểm dừng hợp lệ (không rỗng sau khi cắt khoảng trắng) (Có sẵn)."""
    return isinstance(name, str) and len(name.strip()) > 0


def insert_stop(route, pos, name):
    """Chèn điểm dừng `name` vào vị trí `pos` (đánh số từ 1 đến n + 1) bằng vòng lặp dịch phải.
    Không dùng list.insert().
    Trả về số điểm dừng đã phải dịch chuyển (shifts).
    """
    n = len(route)
    if pos < 1 or pos > n + 1:
        raise ValueError(f"Vị trí phải từ 1 đến {n + 1}")
    if not check_name(name):
        raise ValueError("Tên điểm dừng không được để trống")

    clean_name = name.strip()
    target_idx = pos - 1
    shifts = 0

    # Mở rộng kích thước danh sách thêm 1 ô ở cuối
    route.append("")

    # Dịch ngược từ cuối về vị trí cần chèn để tránh ghi đè dữ liệu (Bẫy 2)
    for i in range(n, target_idx, -1):
        route[i] = route[i - 1]
        shifts += 1

    route[target_idx] = clean_name
    return shifts


def remove_stop(route, pos):
    """Xóa điểm dừng tại vị trí `pos` (đánh số từ 1 đến n) bằng vòng lặp dịch trái.
    Không dùng list.pop(i), list.remove(), del.
    Trả về tuple (tên_điểm_đã_xóa, số_điểm_đã_dịch).
    """
    n = len(route)
    if n == 0:
        raise ValueError("Lộ trình đang trống, không thể xóa")
    if pos < 1 or pos > n:
        raise ValueError(f"Vị trí phải từ 1 đến {n}")

    target_idx = pos - 1
    removed_name = route[target_idx]
    shifts = 0

    # Dịch xuôi từ trước ra sau để lấp vào ô bị xóa (Bẫy 2)
    for i in range(target_idx, n - 1):
        route[i] = route[i + 1]
        shifts += 1

    # Bỏ phần tử thừa ở cuối cùng (pop() không tham số xóa đuôi trong O(1))
    route.pop()
    return removed_name, shifts


def reverse_range(route, left, right):
    """Đảo ngược tại chỗ đoạn con route[left..right] (bao gồm cả 2 đầu mút) bằng hai chỉ số.
    Không dùng reverse(), [::-1], reversed(), cắt lát.
    Trả về số lần đổi chỗ (swaps).
    """
    swaps = 0
    while left < right:
        route[left], route[right] = route[right], route[left]
        swaps += 1
        left += 1
        right -= 1
    return swaps


def reverse_route(route):
    """Đảo ngược toàn bộ lộ trình tại chỗ.
    Trả về số lần đổi chỗ (swaps).
    """
    if len(route) <= 1:
        return 0
    return reverse_range(route, 0, len(route) - 1)


def rotate_route(route, k):
    """Xoay trái lộ trình tại chỗ để bắt đầu từ điểm thứ `k` (1-indexed: 1 <= k <= n).
    Các điểm từ 1 đến k - 1 được dời xuống cuối theo đúng thứ tự.
    Sử dụng thuật toán 3 lần đảo đoạn (Reversal Algorithm), không tạo list mới, không cắt lát.
    Trả về tổng số lần đổi chỗ (swaps).
    """
    n = len(route)
    if n <= 1:
        return 0
    if k < 1 or k > n:
        raise ValueError(f"Vị trí bắt đầu phải từ 1 đến {n}")

    # Bắt đầu từ điểm 1 thì giữ nguyên lộ trình (Bẫy 3)
    if k == 1:
        return 0

    shift = k - 1
    swaps_1 = reverse_range(route, 0, shift - 1)
    swaps_2 = reverse_range(route, shift, n - 1)
    swaps_3 = reverse_range(route, 0, n - 1)
    return swaps_1 + swaps_2 + swaps_3
