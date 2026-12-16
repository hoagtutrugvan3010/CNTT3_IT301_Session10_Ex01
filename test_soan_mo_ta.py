from soan_mo_ta import DescriptionEditor


def test_undo_before_any_write_is_safe():
    editor = DescriptionEditor()
    editor.undo()
    assert editor.text() == ""


def test_redo_before_any_undo_is_safe():
    editor = DescriptionEditor()
    editor.redo()
    assert editor.text() == ""


def test_undo_all_then_redo_all():
    editor = DescriptionEditor()
    editor.write("A")
    editor.write("B")
    editor.undo()
    editor.undo()
    assert editor.text() == ""
    editor.redo()
    editor.redo()
    assert editor.text() == "A B"


def test_new_write_clears_redo_history():
    editor = DescriptionEditor()
    editor.write("A")
    editor.write("B")
    editor.undo()
    editor.write("X")
    editor.redo()
    assert editor.text() == "A X"
