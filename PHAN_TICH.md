
# PHÂN TÍCH – VNEXPRESS BACK FORWARD CLI

## 1. Phân tích chức năng

| Chức năng | Input | Output |
|---|---|---|
| Xem bài đang đọc | Không | Hiển thị mã bài hiện tại |
| Mở bài | Mã bài | Chuyển sang bài mới, lưu bài cũ |
| Quay lại | Không | Mở bài vừa đọc trước đó |
| Tiến tới | Không | Mở lại bài vừa rời đi |
| Xem lịch sử | Chọn back hoặc forward | Hiển thị danh sách bài |
| Thoát | Chọn 6 | Kết thúc chương trình |

Các trường hợp cần xử lý:

- Mã bài phải có dạng A và 3 chữ số.
- Chữ thường được chuyển thành chữ hoa.
- Không cho mở lại bài đang đọc.
- Không có bài để quay lại hoặc tiến tới thì báo lỗi.
- Mở bài mới sau khi quay lại phải xóa danh sách tiến tới.
- Danh sách quay lại chỉ lưu tối đa 5 bài.
- Lịch sử rỗng hiển thị `(trống)`.
- Xem lịch sử không được làm thay đổi dữ liệu.

## 2. Luồng xử lý

1. Khởi tạo Reader với current là A100.
2. Sử dụng deque(maxlen=5) để lưu danh sách quay lại.
3. Sử dụng list làm Stack để lưu danh sách tiến tới.
4. Khi mở bài mới, đưa bài hiện tại vào back, cập nhật current và xóa forward.
5. Khi quay lại, đưa bài hiện tại vào forward rồi lấy bài gần nhất từ back.
6. Khi tiến tới, đưa bài hiện tại vào back rồi lấy bài gần nhất từ forward.
7. Khi xem lịch sử, tạo bản sao đảo ngược để hiển thị, không thay đổi dữ liệu gốc.

## 3. Minh họa trạng thái theo đề

Quy ước: back lưu từ cũ đến mới, forward lưu theo thứ tự Stack (đáy đến đỉnh).

| Thao tác | current | back | forward |
|---|---|---|---|
| Ban đầu | A100 | [] | [] |
| Quay lại | A100 | [] | [] |
| Mở A201 | A201 | [A100] | [] |
| Mở A202 | A202 | [A100, A201] | [] |
| Mở lại A202 | A202 | [A100, A201] | [] |

Mở lại A202 bị từ chối nên trạng thái không thay đổi.

Nếu tiếp tục quay lại:

| Thao tác | current | back | forward |
|---|---|---|---|
| Quay lại | A201 | [A100] | [A202] |
| Tiến tới | A202 | [A100, A201] | [] |

## 4. Vì sao sử dụng deque(maxlen=5)?

Nếu dùng list và xóa phần tử đầu bằng pop(0), Python phải dịch chuyển các phần tử còn lại. Việc này tốn O(n) và dễ xử lý nhầm phần tử.

Với deque(maxlen=5), khi thêm phần tử bằng append() mà đã đủ 5 phần tử, phần tử cũ nhất tự động bị loại bỏ. Bài mới luôn được giữ lại.

## 5. Độ phức tạp

| Thao tác | Độ phức tạp |
|---|---|
| deque.append() | O(1) |
| deque.pop() | O(1) |
| list.append() | O(1) trung bình |
| list.pop() cuối | O(1) |
| list.pop(0) | O(n) |
| Xem lịch sử | O(n) |

## 6. Kết luận

Sử dụng deque giúp giới hạn lịch sử quay lại ở 5 bài gần nhất. List được dùng như Stack cho chức năng tiến tới. Hai cấu trúc này giúp việc chuyển đổi giữa các bài báo nhanh và đúng thứ tự.
