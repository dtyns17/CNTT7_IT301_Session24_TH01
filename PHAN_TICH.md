# Phân tích và thiết kế: bảng test điểm thưởng Co.opmart

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Chọn menu | chuỗi `1`–`5` | Chạy chức năng tương ứng | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |
| 1. Xem bảng | không có | `<k>. <số tiền> -> <điểm> điểm`, rồi `Có <n> dòng test` | không có |
| 2. Thêm dòng | chuỗi `<số tiền> <điểm>`: số tiền nguyên 0–100.000.000 (được viết dấu chấm), điểm nguyên 0–20.000 | `Đã thêm dòng <k>: <số tiền> -> <điểm> điểm` | `Lỗi: ` + `Dòng test gồm số tiền và điểm mong đợi` (không đủ hoặc thừa giá trị); `Số tiền phải là số nguyên từ 0 đến 100000000`; `Điểm mong đợi phải là số nguyên từ 0 đến 20000`; `Số tiền đã có trong bảng: <số tiền>` (bẫy 4). Bảng không đổi. |
| 3. Chạy bản đang chạy | không có | Từng dòng `ĐẠT`/`SAI`, rồi `Bản đang chạy: <đạt>/<tổng> dòng đạt` | Dòng test viết sai như `10000 2` bị báo `SAI` (bẫy 3): kiểm tra lại dòng test |
| 4. Chạy bản mới | không có | Tương tự, tên là `Bản mới`; có dòng sai thì thêm `, dòng sai đầu tiên: <số tiền>` | Hàm báo lỗi: `thực tế lỗi ValueError \| SAI`, chạy tiếp dòng sau (bẫy 1) |
| 5. Thoát | không có | `Bảng có <n> dòng test. Tạm biệt!` | không có |

Bẫy 2 (thiếu dòng biên): không có thông báo lỗi. Bảng chỉ phát hiện được lỗi khi có dòng đứng đúng mốc.
Bẫy 5 (bảng lớn): kết quả in ra không đổi, việc kiểm tra trùng dùng tập `amounts`.

## 2. Luồng chương trình

```
cases = make_cases()
amounts = tập các số tiền trong cases
lặp:
    in menu, đọc lựa chọn
    nếu 1: in từng dòng và tổng số dòng
    nếu 2: đọc chuỗi -> add_case
               parse_case: tách 2 phần, kiểm tra số tiền, kiểm tra điểm
               nếu số tiền đã có trong amounts: báo lỗi
               thêm vào cases và amounts
    nếu 3 hoặc 4: run_table (mỗi dòng: gọi hàm, bắt lỗi, so với mong đợi)
                  -> summary -> in kết quả
    nếu 5: thoát vòng lặp
    khác: báo lựa chọn không hợp lệ
    nếu có ValueError: in "Lỗi: <thông báo>", quay lại menu
in lời chào
```

## 3. Chạy tay hai bản

| Số tiền | points_v1 | points_v2 | Bản mới đúng yêu cầu? |
|---|---|---|---|
| 0đ | 0 | lỗi ValueError | **Sai** |
| 9.999đ | 0 | 0 | Đúng |
| 10.000đ | 1 | 1 | Đúng |
| 499.999đ | 49 | 49 | Đúng |
| 500.000đ | 100 | 50 | **Sai** |
| 500.001đ | 100 | 100 | Đúng |

Hai chỗ bản mới làm sai:

1. `amount <= 0` thì báo lỗi, trong khi hóa đơn 0đ (đổi quà) phải được 0 điểm.
2. Dùng `amount > 500000` thay vì `>=`, nên hóa đơn đúng 500.000đ không được nhân đôi.

## 4. Nhóm biên và dòng test

| Nhóm biên | Dòng test (`số tiền điểm`) | Đã có trong bảng mẫu? |
|---|---|---|
| Số nhỏ nhất | `0 0` | Có |
| Ngay dưới mốc 1 điểm | `9999 0` | Có |
| Đúng mốc 1 điểm | `10000 1` | Có |
| Ngay trên mốc 1 điểm | `10001 1` | Chưa |
| Ngay dưới mốc nhân đôi | `499999 49` | Có |
| Đúng mốc nhân đôi | `500000 100` | Chưa |
| Ngay trên mốc nhân đôi | `500001 100` | Chưa |
| Số lớn nhất | `100000000 20000` | Chưa |

## 5. Vì sao bắt lỗi trong run_table; vì sao dùng tập amounts

**Bắt lỗi:** hàm đang được kiểm thử có thể có lỗi bất kỳ. Nếu không bắt, ví dụ `points_v2(0)` báo `ValueError` ngay dòng đầu, chương trình dừng và các dòng sau không được chạy. `try` đặt bên trong vòng lặp nên mỗi dòng được ghi kết quả riêng, người kiểm thử biết đúng dòng nào sai.

**Tập `amounts`:** kiểm tra `amount in amounts` trên set dùng bảng băm, trung bình O(1). Duyệt list phải so lần lượt từng dòng, O(n). Thêm n dòng thì tổng chi phí là O(n) với set, còn O(n²) với list: 20.000 lần thêm có thể cần khoảng 200 triệu phép so sánh. Đổi lại, set tốn thêm O(n) bộ nhớ và phải được cập nhật cùng lúc với `cases`.
