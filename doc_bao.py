
"""Nghiệp vụ nút Quay lại, Tiến tới trên ứng dụng đọc báo VnExpress."""

from collections import deque

MAX_BACK = 5


class Reader:
    """Lưu trạng thái đọc báo."""

    def __init__(self):
        # Bài đang đọc ban đầu là trang chủ.
        self.current = "A100"

        # Chỉ lưu tối đa 5 bài gần nhất.
        self.back = deque(maxlen=MAX_BACK)

        # List dùng làm Stack cho chức năng tiến tới.
        self.forward = []


def check_code(text):
    """Chuẩn hóa và kiểm tra mã bài báo."""
    code = text.strip().upper()

    if len(code) != 4 or code[0] != "A" or not code[1:].isdigit():
        raise ValueError("Mã bài phải có dạng A và 3 chữ số")

    return code


def visit(reader, text):
    """Mở một bài báo mới."""
    code = check_code(text)

    # Không mở lại bài đang đọc.
    if code == reader.current:
        raise ValueError(f"Bạn đang đọc bài {reader.current}")

    # Lưu bài hiện tại vào lịch sử quay lại.
    reader.back.append(reader.current)

    # Chuyển sang bài mới.
    reader.current = code

    # Mở bài mới thì xóa toàn bộ lịch sử tiến tới.
    reader.forward.clear()

    return reader.current


def go_back(reader):
    """Quay lại bài vừa đọc trước đó."""
    if not reader.back:
        raise ValueError("Không có bài để quay lại")

    # Lưu bài hiện tại để có thể tiến tới.
    reader.forward.append(reader.current)

    # Lấy bài gần nhất trong danh sách quay lại.
    reader.current = reader.back.pop()

    return reader.current


def go_forward(reader):
    """Tiến tới bài vừa rời đi."""
    if not reader.forward:
        raise ValueError("Không có bài để tiến tới")

    # Lưu bài hiện tại vào lịch sử quay lại.
    reader.back.append(reader.current)

    # Lấy bài ở đỉnh Stack tiến tới.
    reader.current = reader.forward.pop()

    return reader.current


def history(reader, which):
    """Lấy danh sách lịch sử theo thứ tự sẽ mở trước."""

    if which == "back":
        return list(reversed(reader.back))

    if which == "forward":
        return list(reversed(reader.forward))

    raise ValueError('Lịch sử phải là "back" hoặc "forward"')
