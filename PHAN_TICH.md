# Phân tích và thiết kế: bảng xếp hạng sản phẩm bán chạy

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| top_k_v1(sales, k) | sales: list các dict, mỗi dict có code dạng chuỗi và sold dạng số; k: số nguyên | List k bộ (mã, số lượng bán) đứng đầu, số bán giảm dần và sản phẩm đăng trước đứng trên khi bán bằng nhau | k <= 0 hoặc sales rỗng -> []; k lớn hơn số sản phẩm -> trả toàn bộ danh sách đã xếp hạng |
| top_k_v2(sales, k) | sales: list các dict, mỗi dict có code dạng chuỗi và sold dạng số; k: số nguyên | Cùng kết quả xếp hạng với top_k_v1 | Cùng các trường hợp của top_k_v1 |
| top_message(sales, k) | sales: list các dict; k: số nguyên | Thông báo "Top x bán chạy: mã (bán), ..." trong đó x là số sản phẩm thực tế | k <= 0 -> thông báo số k không hợp lệ; sales rỗng -> thông báo chưa bán được sản phẩm |

## 2. Giải pháp 1

Ý tưởng: Sao thứ tự cần thiết bằng sorted trên toàn bộ danh sách. Khóa sắp xếp là số lượng bán với dấu trừ để giảm dần. Python sort ổn định, nên hai sản phẩm có sold bằng nhau giữ nguyên thứ tự đăng bán mà không sửa sales gốc.

Minh họa trên ví dụ ở mục 1: SP03 (120) đứng đầu; SP01 (95) đứng trước SP05 (95); tiếp theo SP06 (60), SP02 (40), SP04 (7). Với k = 3, lấy ba phần tử đầu là SP03, SP01, SP05.

Mã giả:

    Nếu k <= 0 hoặc sales rỗng: trả []
    Tạo danh sách ranked bằng cách sắp xếp sales theo sold giảm dần
    Lấy tối đa k phần tử đầu của ranked
    Chuyển thành list các bộ (code, sold)
    Trả kết quả

## 3. Giải pháp 2

Ý tưởng: Dùng heapq.nsmallest để duyệt chỉ một lượt dữ liệu và giữ k phần tử tốt nhất. Khóa là (-sold, index), trong đó index biểu thị thứ tự đăng bán. Sản phẩm bán cao và đứng trước có khóa nhỏ nên được chọn trước.

Minh họa trên ví dụ ở mục 1: khi xét SP01 và SP05 đều bán 95, index 0 nhỏ hơn index 4 nên SP01 xếp trước SP05. Với k = 3, heap tìm SP03, SP01, SP05 mà không thay đổi sales.

Mã giả:

    Nếu k <= 0 hoặc sales rỗng: trả []
    selected = heapq.nsmallest(k, enumerate(sales),
                               key = (-sold, index))
    Với mỗi (_index, product) trong selected:
        Thêm (product.code, product.sold) vào kết quả
    Trả kết quả

## 4. Đo thời gian bằng timeit

Dữ liệu đo gồm 200.000 sản phẩm được tạo cố định bằng random seed 14, so với k = 3, 100 và 2.000. Mỗi lần đo dùng timeit.repeat với repeat = 5, number = 1 và ghi số nhỏ nhất.

| n | k | Giải pháp 1: sorted (giây) | Giải pháp 2: heap (giây) |
|---|---|---|---|
| 200.000 | 3 | 0.062247 | 0.028938 |
| 200.000 | 100 | 0.063290 | 0.029489 |
| 200.000 | 2.000 | 0.062224 | 0.040175 |

Phiên bản Python: Python 3.13.14.

Máy đo: Windows 11, Intel64 Family 6 Model 141 Stepping 1, CPU Intel64 (GenuineIntel).

## 5. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | O(n log n) để sắp xếp toàn bộ; O(n) để tạo list kết quả đã sắp xếp | O(n log k) khi duyệt n sản phẩm và giữ heap k phần tử |
| Bộ nhớ phụ (Big-O) | O(n) cho danh sách được sắp xếp sao chép | O(k) cho heap; O(k) cho kết quả đầu ra |
| Kết quả đo | Khoảng 0.062 giây cho cả ba giá trị k | Khoảng 0.029 giây với k = 3 hoặc 100; 0.040 giây với k = 2.000 |
| Dễ đọc, dễ bảo trì | Rất dễ hiểu, ít mã, khai thác đặc tính sort ổn định của Python | Cần hiểu heapq.nsmallest, khóa -sold và index để giữ thứ tự đăng bán |
| Phù hợp với bối cảnh | Nhanh và ổn khi k lớn, nhưng luôn sắp xếp 200.000 sản phẩm dù chỉ cần top 3 | Rất phù hợp với k nhỏ; vẫn hoạt động khi k tăng và không tạo bản sao toàn bộ |

Giải pháp được chọn: giải pháp 2, dùng heapq.nsmallest trong top_message.

Lý do: phần lớn người bán xem k = 3 hoặc k = 10. Trong đo thời gian thực tế, cách heap nhanh hơn cách sorted rõ rệt khi k = 3 và k = 100, đồng thời chỉ giữ tối đa k phần tử thay vì sao sắp xếp toàn bộ n sản phẩm. Khi k = 2.000, khoảng cách vẫn có lợi cho heap (0.040175 giây so với 0.062224 giây). Vì vậy giải pháp heap phù hợp hơn với màn hình top k của gian hàng.

## 6. Chạy tay

| Sản phẩm được xét | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| SP01 | [SP01(95)] | [SP01(95)] |
| SP02 | [SP01(95), SP02(40)] | [SP01(95), SP02(40)] |
| SP03 | [SP03(120), SP01(95), SP02(40)] | [SP03(120), SP01(95), SP02(40)] |
| SP04 | [SP03(120), SP01(95), SP02(40), SP04(7)] | [SP03(120), SP01(95), SP02(40)] |
| SP05 | [SP03(120), SP01(95), SP05(95), SP02(40), SP04(7)] | [SP03(120), SP01(95), SP05(95)] |
| SP06 | [SP03(120), SP01(95), SP05(95), SP06(60), SP02(40), SP04(7)] | [SP03(120), SP01(95), SP05(95)] |
