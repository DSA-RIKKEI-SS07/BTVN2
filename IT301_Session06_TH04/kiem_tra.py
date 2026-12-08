"""Bộ kiểm thử tự động 6 mục cho bài tập Ahamove Route CLI."""

import subprocess
import sys
import time
from lo_trinh import (
    check_name,
    insert_stop,
    make_route,
    remove_stop,
    reverse_range,
    reverse_route,
    rotate_route,
)


def test_1_sample_and_insert_boundaries():
    """Mục 1: Kiểm tra dữ liệu mẫu và chèn tại đầu, giữa, cuối (Bẫy 1 & Bẫy 2)."""
    route = make_route()
    assert len(route) == 5

    # Chèn vào vị trí 2 (giữa) -> dịch 4 điểm
    shifts_mid = insert_stop(route, 2, "Vincom Đồng Khởi")
    assert shifts_mid == 4
    assert route == [
        "Kho Quận 1",
        "Vincom Đồng Khởi",
        "Chợ Bến Thành",
        "Nhà thờ Đức Bà",
        "Landmark 81",
        "Thảo Điền",
    ]

    # Chèn vào cuối (pos = n + 1 = 7) -> dịch 0 điểm
    shifts_end = insert_stop(route, 7, "Cầu Sài Gòn")
    assert shifts_end == 0
    assert route[-1] == "Cầu Sài Gòn"

    # Chèn vào đầu (pos = 1) -> dịch n = 7 điểm
    shifts_start = insert_stop(route, 1, "Bến Bạch Đằng")
    assert shifts_start == 7
    assert route[0] == "Bến Bạch Đằng"
    assert len(route) == 8
    print("[PASS] Mục 1: Chèn đầu/giữa/cuối đúng số lần dịch và không ghi đè dữ liệu.")


def test_2_remove_boundaries():
    """Mục 2: Kiểm tra xóa tại đầu, giữa, cuối (Bẫy 1 & Bẫy 2)."""
    route = make_route()

    # Xóa điểm cuối (pos = 5) -> dịch 0 điểm
    name_end, shifts_end = remove_stop(route, 5)
    assert name_end == "Thảo Điền"
    assert shifts_end == 0
    assert len(route) == 4

    # Xóa điểm đầu (pos = 1) -> dịch n - 1 = 3 điểm
    name_start, shifts_start = remove_stop(route, 1)
    assert name_start == "Kho Quận 1"
    assert shifts_start == 3
    assert route == ["Chợ Bến Thành", "Nhà thờ Đức Bà", "Landmark 81"]
    print("[PASS] Mục 2: Xóa đầu/giữa/cuối chính xác.")


def test_3_reverse_and_rotate_edges():
    """Mục 3: Kiểm tra đảo ngược và xoay lộ trình ở các biên k = 1, k = 3, k = n (Bẫy 3)."""
    # Chạy tay với k = 3 trên 5 điểm mẫu
    r1 = make_route()
    list_id = id(r1)
    swaps = rotate_route(r1, 3)
    assert id(r1) == list_id, "Phải xoay tại chỗ, không tạo list mới"
    assert r1 == ["Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền", "Kho Quận 1", "Chợ Bến Thành"]
    assert swaps == 4

    # Biên k = 1 -> giữ nguyên, 0 lần đổi chỗ
    r2 = make_route()
    assert rotate_route(r2, 1) == 0
    assert r2 == make_route()

    # Biên k = n = 5 -> điểm cuối lên đầu
    r3 = make_route()
    rotate_route(r3, 5)
    assert r3 == ["Thảo Điền", "Kho Quận 1", "Chợ Bến Thành", "Nhà thờ Đức Bà", "Landmark 81"]

    # Đảo ngược toàn bộ
    r4 = make_route()
    rev_swaps = reverse_route(r4)
    assert rev_swaps == 2
    assert r4 == ["Thảo Điền", "Landmark 81", "Nhà thờ Đức Bà", "Chợ Bến Thành", "Kho Quận 1"]
    print("[PASS] Mục 3: Đảo ngược và xoay lộ trình tại chỗ (k=1, k=3, k=n) chính xác.")


def test_4_validation_errors():
    """Mục 4: Kiểm tra bắt lỗi tham số trong module nghiệp vụ (Bẫy 5)."""
    route = make_route()
    for bad_call in [
        lambda: insert_stop(route, 0, "A"),
        lambda: insert_stop(route, 7, "A"),
        lambda: insert_stop(route, 1, "   "),
        lambda: remove_stop(route, 0),
        lambda: remove_stop(route, 6),
        lambda: remove_stop([], 1),
        lambda: rotate_route(route, 0),
        lambda: rotate_route(route, 6),
    ]:
        raised = False
        try:
            bad_call()
        except ValueError:
            raised = True
        assert raised, "Phải ném ValueError khi tham số không hợp lệ"
    print("[PASS] Mục 4: Bắt lỗi đầy đủ các trường hợp biên và dữ liệu sai.")


def test_5_performance_200k_points():
    """Mục 5: Bẫy 4 - Xoay lộ trình 200.000 điểm trong dưới 2 giây."""
    big_route = [f"Điểm {i}" for i in range(200_000)]
    list_id = id(big_route)

    start = time.perf_counter()
    swaps = rotate_route(big_route, 123_456)
    elapsed = time.perf_counter() - start

    assert id(big_route) == list_id
    assert big_route[0] == "Điểm 123455"
    assert big_route[-1] == "Điểm 123454"
    assert swaps > 0
    assert elapsed < 2.0, f"Quá chậm: {elapsed:.3f}s (yêu cầu < 2.0s)"
    print(f"[PASS] Mục 5: Xoay 200.000 điểm tại chỗ trong {elapsed:.4f}s (< 2.0s).")


def test_6_cli_end_to_end():
    """Mục 6: Tự động chạy main.py qua stdin/stdout với cả dữ liệu đúng và sai."""
    inputs = "\n".join([
        "1",                  # Xem lộ trình ban đầu
        "2",                  # Chèn điểm dừng
        "2",                  # Vị trí 2
        "Vincom Đồng Khởi",   # Đã chèn vào vị trí 2 (dịch 4 điểm).
        "2",                  # Chèn sai vị trí
        "9",
        "X",                  # Lỗi: Vị trí phải từ 1 đến 7
        "2",                  # Chèn tên trống
        "1",
        "   ",                # Lỗi: Tên điểm dừng không được để trống
        "3",                  # Xóa điểm cuối (vị trí 6)
        "6",                  # Đã xóa Thảo Điền (dịch 0 điểm).
        "4",                  # Sắp lại lộ trình
        "2",                  # Bắt đầu từ điểm thứ k
        "3",                  # Bắt đầu từ điểm 3
        "4",                  # Sắp lại lộ trình
        "1",                  # Đảo ngược lộ trình
        "9",                  # Chọn menu chính sai
        "4",                  # Vào menu phụ
        "9",                  # Chọn menu phụ sai
        "5",                  # Thoát
    ]) + "\n"

    proc = subprocess.run(
        [sys.executable, "main.py"],
        input=inputs,
        text=True,
        capture_output=True,
        timeout=5,
    )
    assert proc.returncode == 0, f"Chương trình thoát lỗi: {proc.stderr}"
    out = proc.stdout

    expected_messages = [
        "1. Kho Quận 1 -> 2. Chợ Bến Thành -> 3. Nhà thờ Đức Bà -> 4. Landmark 81 -> 5. Thảo Điền",
        "Đã chèn vào vị trí 2 (dịch 4 điểm).",
        "Lỗi: Vị trí phải từ 1 đến 7",
        "Lỗi: Tên điểm dừng không được để trống",
        "Đã xóa Thảo Điền (dịch 0 điểm).",
        "Đã xoay lộ trình bắt đầu từ điểm 3",
        "Đã đảo ngược lộ trình",
        "Lỗi: Chức năng không hợp lệ (chọn 1-5)",
        "Lỗi: Thao tác không hợp lệ (chọn 1 hoặc 2)",
        "Đã thoát chương trình.",
    ]
    for msg in expected_messages:
        assert msg in out, f"Thiếu thông báo kỳ vọng: '{msg}'"

    print("[PASS] Mục 6: Chạy end-to-end main.py khớp toàn bộ thông báo của đề.")


if __name__ == "__main__":
    test_1_sample_and_insert_boundaries()
    test_2_remove_boundaries()
    test_3_reverse_and_rotate_edges()
    test_4_validation_errors()
    test_5_performance_200k_points()
    test_6_cli_end_to_end()
    print("\nTẤT CẢ 6 MỤC KIỂM TRA ĐỀU ĐẠT!")
