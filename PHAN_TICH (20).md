# phan_tich — bài 3: hoàn tác và làm lại

## 1 — truy vết mã cũ

- ký hiệu A = "tai nghe", B = "không dây", C = "chống ồn", X = "pin 30 giờ"

| thao tác | parts | undo_stack | redo_stack |
|---|---|---|---|
| khởi tạo | [] | [] | [] |
| write(A) | [A] | [A] | [] |
| write(B) | [A, B] | [A, B] | [] |
| write(C) | [A, B, C] | [A, B, C] | [] |
| undo() | [A, B] | [A, B] | [C] |
| redo() | [A, B, C] | [A, B] | [] |
| undo() | [A, B] | [A] | [B] |

- lỗi nằm ở hàm redo vì chỉ thêm cụm từ vào parts mà không đưa nó trở lại undo_stack
- hai ngăn xếp bị lệch so với nội dung đang có
- undo tiếp theo lấy nhầm cụm từ và cuối cùng gây lỗi khi undo_stack rỗng

## 2 — sửa hàm redo

- lấy cụm từ trên cùng của redo_stack
- thêm cụm từ đó vào parts
- đưa cụm từ trở lại undo_stack
- với thao tác viết A, B rồi hoàn tác, làm lại và hoàn tác, kết quả cuối cùng là A

## 3 — sửa hàm write

- khi viết cụm từ mới cần xóa redo_stack bằng `self.redo_stack.clear()`
- thao tác mới đã tạo ra nội dung mới nên không được khôi phục những cụm từ đã bị xóa trước đó
- ví dụ viết A, B, hoàn tác rồi viết X và làm lại thì kết quả đúng là A X

## 4 — sửa hàm undo

- kiểm tra undo_stack có rỗng hay không trước khi pop
- nếu rỗng thì dùng return để giữ nguyên nội dung
- không nên dùng try/except cho toàn bộ hàm vì có thể che giấu những lỗi khác trong chương trình

## 5 — độ phức tạp

- write: O(r) trong trường hợp phải xóa redo_stack, append là O(1)
- undo: O(1)
- redo: O(1)
- text: O(n)
- n là số cụm từ hiện có
- r là số cụm từ trong redo_stack

## 6 — bốn bộ dữ liệu kiểm thử

- trường hợp 1: hoàn tác khi chưa viết gì → kết quả mong đợi là chuỗi rỗng `""`
- trường hợp 2: làm lại khi chưa hoàn tác → kết quả mong đợi là chuỗi rỗng `""`
- trường hợp 3: viết A, B rồi hoàn tác hai lần và làm lại hai lần → kết quả mong đợi là `"A B"`
- trường hợp 4: viết A, B, hoàn tác rồi viết X và làm lại → kết quả mong đợi là `"A X"`

## 7 — vì sao dùng hai ngăn xếp thay vì hàng đợi

- hoàn tác cần gỡ thao tác mới nhất trước
- làm lại cần khôi phục thao tác vừa bị gỡ gần nhất
- ngăn xếp hoạt động theo nguyên tắc LIFO, vào sau ra trước nên phù hợp
- hàng đợi hoạt động theo nguyên tắc FIFO, vào trước ra trước nên không phù hợp