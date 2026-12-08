# PHÂN TÍCH VÀ THIẾT KẾ — AHAMOVE ROUTE CLI

## 1. Phân tích Input / Output & Xử lý Edge Cases (Bẫy dữ liệu)

### Chức năng 1: Xem lộ trình (`show_route`)
* **Input:** Danh sách `route` hiện tại gồm $n$ tên điểm dừng.
* **Output trường hợp thường:** In trên một dòng theo định dạng `1. <Điểm 1> -> 2. <Điểm 2> -> ... -> n. <Điểm n>`.
* **Xử lý bẫy:**
  * *Lộ trình rỗng ($n = 0$):* In thông báo `"Lộ trình trống."` mà không gặp lỗi chỉ số.

### Chức năng 2: Chèn điểm dừng (`insert_stop`)
* **Input:** `pos` (vị trí chèn nguyên dương), `name` (tên điểm dừng).
* **Output trường hợp thường:** Chèn `name` vào vị trí `pos` ($1 \le \text{pos} \le n + 1$), in `"Đã chèn vào vị trí <i> (dịch <k> điểm)."`.
* **Xử lý bẫy:**
  * *Bẫy 1 (Hai đầu):* Chèn cuối (`pos = n + 1`) dịch `0` điểm; chèn đầu (`pos = 1`) dịch `n` điểm.
  * *Bẫy 2 (Chiều dịch chuyển):* Duyệt ngược từ chỉ số `n` lùi về `pos` (`route[i] = route[i - 1]`) để tránh ghi đè làm mất điểm dừng phía sau.
  * *Bẫy 5 (Nhập sai):*
    * Vị trí không phải số nguyên $\rightarrow$ `"Lỗi: Vị trí phải là số nguyên"`.
    * Vị trí nằm ngoài `[1, n + 1]` $\rightarrow$ `"Lỗi: Vị trí phải từ 1 đến <n+1>"`.
    * Tên trống hoặc toàn khoảng trắng $\rightarrow$ `"Lỗi: Tên điểm dừng không được để trống"`.

### Chức năng 3: Xóa điểm dừng (`remove_stop`)
* **Input:** `pos` (vị trí điểm cần xóa).
* **Output trường hợp thường:** Xóa điểm tại `pos` ($1 \le \text{pos} \le n$), in `"Đã xóa <tên> (dịch <k> điểm)."`.
* **Xử lý bẫy:**
  * *Bẫy 1 (Hai đầu):* Xóa điểm cuối (`pos = n`) dịch `0` điểm; xóa điểm đầu (`pos = 1`) dịch `n - 1` điểm.
  * *Bẫy 2 (Chiều dịch chuyển):* Duyệt xuôi từ `pos - 1` đến `n - 2` (`route[i] = route[i + 1]`), sau đó gọi `route.pop()` để cắt ô cuối.
  * *Bẫy 5 (Nhập sai):*
    * Lộ trình rỗng ($n = 0$) $\rightarrow$ `"Lỗi: Lộ trình đang trống, không thể xóa"`.
    * Vị trí không phải số nguyên $\rightarrow$ `"Lỗi: Vị trí phải là số nguyên"`.
    * Vị trí nằm ngoài `[1, n]` $\rightarrow$ `"Lỗi: Vị trí phải từ 1 đến <n>"`.

### Chức năng 4: Sắp lại lộ trình (Menu phụ)
* **Thao tác 1 — Đảo ngược lộ trình (`reverse_route`):**
  * *Input:* `route`.
  * *Output:* Đảo ngược toàn bộ danh sách tại chỗ bằng hai con trỏ `left` và `right`, in `"Đã đảo ngược lộ trình (đổi chỗ <swaps> lần)."`.
* **Thao tác 2 — Bắt đầu từ điểm thứ $k$ (`rotate_route`):**
  * *Input:* `route`, vị trí bắt đầu `k` ($1 \le k \le n$).
  * *Output:* Xoay trái danh sách tại chỗ bằng thuật toán 3 lần đảo đoạn, in `"Đã xoay lộ trình bắt đầu từ điểm <k> (đổi chỗ <swaps> lần)."`.
  * *Bẫy 3 (Xoay ở biên):* Nếu $k = 1$, giữ nguyên danh sách (`0` lần đổi chỗ); nếu $k = n$, điểm cuối được đưa lên đầu.
  * *Bẫy 4 (Lộ trình dài):* Với $n = 200.000$ điểm, xoay tại chỗ hoàn thành trong khoảng $0.02 - 0.05$ giây (< 2 giây).
  * *Bẫy 5 (Nhập sai):* Lộ trình rỗng, $k$ không phải số nguyên, hoặc $k \notin [1, n]$ đều báo lỗi rõ ràng và không làm dừng chương trình.

### Chức năng 5 & Điều hướng Menu
* Menu chính nhập ngoài `1-5` $\rightarrow$ `"Lỗi: Chức năng không hợp lệ (chọn 1-5)"`.
* Menu phụ nhập ngoài `1-2` $\rightarrow$ `"Lỗi: Thao tác không hợp lệ (chọn 1 hoặc 2)"`.
* Chọn `5` $\rightarrow$ In `"Đã thoát chương trình."` và kết thúc.

---

## 2. Luồng chương trình (Mã giả)

```text
HÀM insert_stop(route, pos, name):
    n <- len(route)
    KIỂM TRA 1 <= pos <= n + 1 VÀ check_name(name)
    route.append("")
    shifts <- 0
    CHO i TỪ n GIẢM VỀ pos:
        route[i] <- route[i - 1]
        shifts <- shifts + 1
    route[pos - 1] <- name.strip()
    TRẢ VỀ shifts

HÀM remove_stop(route, pos):
    n <- len(route)
    KIỂM TRA n > 0 VÀ 1 <= pos <= n
    removed_name <- route[pos - 1]
    shifts <- 0
    CHO i TỪ pos - 1 TĂNG ĐẾN n - 2:
        route[i] <- route[i + 1]
        shifts <- shifts + 1
    route.pop()
    TRẢ VỀ (removed_name, shifts)

HÀM reverse_range(route, left, right):
    swaps <- 0
    TRONG KHI left < right:
        HOÁN ĐỔI route[left] VÀ route[right]
        swaps <- swaps + 1
        left <- left + 1
        right <- right - 1
    TRẢ VỀ swaps

HÀM rotate_route(route, k):
    n <- len(route)
    NẾU n <= 1 HOẶC k == 1: TRẢ VỀ 0
    shift <- k - 1
    s1 <- reverse_range(route, 0, shift - 1)
    s2 <- reverse_range(route, shift, n - 1)
    s3 <- reverse_range(route, 0, n - 1)
    TRẢ VỀ s1 + s2 + s3
```

---

## 3. Bảng phân tích số điểm phải dịch & Độ phức tạp Big-O

Với lộ trình hiện có **$n$** điểm dừng:

| Thao tác | Vị trí đầu (`pos = 1`) | Vị trí giữa (`pos = i`) | Vị trí cuối (`pos = n + 1` hoặc `pos = n`) | Độ phức tạp thời gian (Big-O) |
| :--- | :---: | :---: | :---: | :---: |
| **Chèn điểm (`insert_stop`)** | Dịch **$n$** điểm | Dịch **$n - i + 1$** điểm | Dịch **$0$** điểm | Trung bình & Tệ nhất: **$O(n)$**; Tốt nhất (cuối): **$O(1)$** |
| **Xóa điểm (`remove_stop`)** | Dịch **$n - 1$** điểm | Dịch **$n - i$** điểm | Dịch **$0$** điểm | Trung bình & Tệ nhất: **$O(n)$**; Tốt nhất (cuối): **$O(1)$** |

---

## 4. Chạy tay & Phân tích thuật toán xoay lộ trình `rotate_route(route, k=3)`

### Chạy tay trên 5 điểm mẫu với `k = 3` (`shift = k - 1 = 2`)
Danh sách ban đầu ($n = 5$):
`[0: "Kho Quận 1", 1: "Chợ Bến Thành", 2: "Nhà thờ Đức Bà", 3: "Landmark 81", 4: "Thảo Điền"]`

1. **Lần đảo 1 — Đảo đoạn đầu `reverse_range(route, 0, 1)`** (2 điểm trước điểm thứ 3):
   * Đổi chỗ chỉ số `0` và `1` (`1` lần đổi chỗ).
   * Danh sách sau bước 1:
     `["Chợ Bến Thành", "Kho Quận 1", "Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền"]`
2. **Lần đảo 2 — Đảo đoạn sau `reverse_range(route, 2, 4)`** (từ điểm thứ 3 đến hết):
   * Đổi chỗ chỉ số `2` và `4` (`1` lần đổi chỗ; chỉ số `3` ở giữa giữ nguyên).
   * Danh sách sau bước 2:
     `["Chợ Bến Thành", "Kho Quận 1", "Thảo Điền", "Landmark 81", "Nhà thờ Đức Bà"]`
3. **Lần đảo 3 — Đảo toàn bộ lộ trình `reverse_range(route, 0, 4)`**:
   * Đổi chỗ (`0` $\leftrightarrow$ `4`) và (`1` $\leftrightarrow$ `3`) (`2` lần đổi chỗ).
   * Danh sách kết quả cuối cùng:
     `["Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền", "Kho Quận 1", "Chợ Bến Thành"]`
   * **Tổng số lần đổi chỗ:** $1 + 1 + 2 = 4$ lần.

### Vì sao ba lần đảo đoạn cho đúng kết quả?
* Gọi lộ trình ban đầu gồm hai khối liên tiếp $A = [a_1, \dots, a_{k-1}]$ và $B = [b_k, \dots, b_n]$, ta viết lộ trình là $AB$.
* Lần đảo 1 biến $A$ thành $A^R$ (đảo ngược thứ tự $A$), lần đảo 2 biến $B$ thành $B^R$ (đảo ngược thứ tự $B$). Lúc này mảng có dạng $A^R B^R$.
* Lần đảo 3 đảo ngược toàn bộ mảng $(A^R B^R)^R = (B^R)^R (A^R)^R = BA$.
* Hai lần đảo liên tiếp trên cùng một khối trả lại đúng thứ tự gốc của từng khối nhưng đã hoán đổi vị trí khối $B$ lên trước khối $A$.

### Số lần đổi chỗ theo $n$ và So sánh bộ nhớ phụ với cách cắt lát
* **Số lần đổi chỗ theo $n$ (khi $1 < k \le n$):**
  * Lần đảo 1 (độ dài $s = k - 1$): thực hiện $\lfloor \frac{s}{2} \rfloor$ lần đổi chỗ.
  * Lần đảo 2 (độ dài $n - s$): thực hiện $\lfloor \frac{n - s}{2} \rfloor$ lần đổi chỗ.
  * Lần đảo 3 (độ dài $n$): thực hiện $\lfloor \frac{n}{2} \rfloor$ lần đổi chỗ.
  * Tổng số lần đổi chỗ:
    $$\text{swaps} = \left\lfloor \frac{k - 1}{2} \right\rfloor + \left\lfloor \frac{n - k + 1}{2} \right\rfloor + \left\lfloor \frac{n}{2} \right\rfloor \approx n$$
    (Chính xác nằm trong khoảng $[n - 2, n]$ tùy tính chẵn lẻ của $n$ và $k$, độ phức tạp thời gian **$O(n)$**).
* **So sánh bộ nhớ phụ (Auxiliary Space):**
  * **Ba lần đảo tại chỗ:** Chỉ dùng các biến chỉ số nguyên (`left`, `right`, `swaps`), không cấp phát danh sách mới $\rightarrow$ Bộ nhớ phụ **$O(1)$**.
  * **Cách cắt lát (`route[k-1:] + route[:k-1]`):** Phải tạo 2 danh sách con trung gian và 1 danh sách ghép mới có tổng kích thước $2n$ con trỏ $\rightarrow$ Bộ nhớ phụ **$O(n)$**, tốn thêm hàng megabyte RAM và thời gian cấp phát/thu gom rác khi $n$ lên tới hàng trăm nghìn điểm.
