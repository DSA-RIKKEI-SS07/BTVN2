"""Chương trình giao diện dòng lệnh (CLI) quản lý lộ trình tài xế Ahamove."""

from lo_trinh import (
    check_name,
    insert_stop,
    make_route,
    remove_stop,
    reverse_route,
    rotate_route,
)


def print_main_menu():
    """In menu chức năng chính."""
    print("===== AHAMOVE - LỘ TRÌNH HÔM NAY =====")
    print("1. Xem lộ trình")
    print("2. Chèn điểm dừng")
    print("3. Xóa điểm dừng")
    print("4. Sắp lại lộ trình")
    print("5. Thoát")


def show_route(route):
    """Hiển thị lộ trình hiện tại theo dạng: 1. Điểm A -> 2. Điểm B -> ..."""
    if not route:
        print("Lộ trình trống.")
        return

    parts = [f"{idx}. {stop}" for idx, stop in enumerate(route, start=1)]
    print(" -> ".join(parts))


def handle_insert(route):
    """Xử lý luồng nhập và chèn điểm dừng mới."""
    pos_raw = input("Vị trí chèn: ").strip()
    name = input("Tên điểm dừng: ")

    try:
        pos = int(pos_raw)
    except ValueError:
        print("Lỗi: Vị trí phải là số nguyên")
        return

    n = len(route)
    if pos < 1 or pos > n + 1:
        print(f"Lỗi: Vị trí phải từ 1 đến {n + 1}")
        return

    if not check_name(name):
        print("Lỗi: Tên điểm dừng không được để trống")
        return

    shifts = insert_stop(route, pos, name)
    print(f"Đã chèn vào vị trí {pos} (dịch {shifts} điểm).")


def handle_remove(route):
    """Xử lý luồng xóa điểm dừng theo vị trí."""
    n = len(route)
    if n == 0:
        print("Lỗi: Lộ trình đang trống, không thể xóa")
        return

    pos_raw = input("Vị trí xóa: ").strip()
    try:
        pos = int(pos_raw)
    except ValueError:
        print("Lỗi: Vị trí phải là số nguyên")
        return

    if pos < 1 or pos > n:
        print(f"Lỗi: Vị trí phải từ 1 đến {n}")
        return

    removed_name, shifts = remove_stop(route, pos)
    print(f"Đã xóa {removed_name} (dịch {shifts} điểm).")


def handle_reorder(route):
    """Xử lý menu phụ sắp lại lộ trình (đảo ngược hoặc xoay bắt đầu từ điểm k)."""
    print("1. Đảo ngược lộ trình  2. Bắt đầu từ điểm thứ k")
    sub_choice = input("Chọn thao tác: ").strip()

    if sub_choice == "1":
        swaps = reverse_route(route)
        print(f"Đã đảo ngược lộ trình (đổi chỗ {swaps} lần).")
    elif sub_choice == "2":
        n = len(route)
        if n == 0:
            print("Lỗi: Lộ trình đang trống")
            return
        k_raw = input("Bắt đầu từ điểm thứ: ").strip()
        try:
            k = int(k_raw)
        except ValueError:
            print("Lỗi: Vị trí phải là số nguyên")
            return
        if k < 1 or k > n:
            print(f"Lỗi: Vị trí phải từ 1 đến {n}")
            return
        swaps = rotate_route(route, k)
        print(f"Đã xoay lộ trình bắt đầu từ điểm {k} (đổi chỗ {swaps} lần).")
    else:
        print("Lỗi: Thao tác không hợp lệ (chọn 1 hoặc 2)")


def main():
    """Vòng lặp điều khiển chính của ứng dụng CLI."""
    route = make_route()

    while True:
        print_main_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            show_route(route)
        elif choice == "2":
            handle_insert(route)
        elif choice == "3":
            handle_remove(route)
        elif choice == "4":
            handle_reorder(route)
        elif choice == "5":
            print("Đã thoát chương trình.")
            break
        else:
            print("Lỗi: Chức năng không hợp lệ (chọn 1-5)")

        print()


if __name__ == "__main__":
    main()
