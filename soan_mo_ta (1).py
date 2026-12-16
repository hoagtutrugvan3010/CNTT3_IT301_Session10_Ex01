"""Trình soạn mô tả sản phẩm có hoàn tác và làm lại cho người bán Tiki."""


class DescriptionEditor:
    """Soạn mô tả theo từng cụm từ, hỗ trợ hoàn tác và làm lại."""

    def __init__(self):
        self.parts = []
        self.undo_stack = []
        self.redo_stack = []

    def write(self, part):
        """Thêm cụm từ mới và xóa lịch sử làm lại đã lỗi thời."""
        self.parts.append(part)
        self.undo_stack.append(part)
        self.redo_stack.clear()

    def undo(self):
        """Gỡ cụm gần nhất; không làm gì nếu không còn cụm để gỡ."""
        if not self.undo_stack:
            return
        part = self.undo_stack.pop()
        self.parts.pop()
        self.redo_stack.append(part)

    def redo(self):
        """Khôi phục cụm vừa hoàn tác; không làm gì nếu không có."""
        if not self.redo_stack:
            return
        part = self.redo_stack.pop()
        self.parts.append(part)
        self.undo_stack.append(part)

    def text(self):
        """Trả về mô tả hiện tại, các cụm cách nhau bởi một dấu cách."""
        return " ".join(self.parts)


if __name__ == "__main__":
    ed = DescriptionEditor()
    for part in ("Tai nghe", "không dây", "chống ồn"):
        ed.write(part)
    ed.undo()
    print("Hoàn tác:", ed.text())
    ed.redo()
    ed.undo()
    print("Làm lại rồi hoàn tác:", ed.text())
    ed.write("pin 30 giờ")
    ed.redo()
    print("Viết mới rồi làm lại:", ed.text())
    for _ in range(5):
        ed.undo()
    print("Hoàn tác 5 lần:", repr(ed.text()))
