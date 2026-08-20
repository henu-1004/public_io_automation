"""Reusable Excel drag-and-drop area."""

from pathlib import Path

from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QDragEnterEvent, QDropEvent
from PySide6.QtWidgets import QFrame, QLabel, QSizePolicy, QVBoxLayout


SUPPORTED_EXCEL_SUFFIXES = {".xlsx", ".xlsm"}


class ExcelDropArea(QFrame):
    file_selected = Signal(object)
    selection_rejected = Signal(str)

    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        self.setAcceptDrops(True)
        # 다른 입력 영역이 추가되어도 Drag & Drop 영역이 세로로 눌리지 않게 한다.
        self.setMinimumHeight(120)
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        self.setObjectName("excelDropArea")
        self._label = QLabel("Drag & drop an Excel workbook here")
        self._label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout = QVBoxLayout(self)
        layout.addWidget(self._label)

    def set_selected_file(self, path: Path) -> None:
        self._label.setText(f"Selected\n{path.name}")

    def dragEnterEvent(self, event: QDragEnterEvent) -> None:
        if event.mimeData().hasUrls():
            event.acceptProposedAction()
        else:
            event.ignore()

    def dropEvent(self, event: QDropEvent) -> None:
        paths = [Path(url.toLocalFile()) for url in event.mimeData().urls() if url.isLocalFile()]
        if len(paths) != 1:
            self.selection_rejected.emit("Select one Excel workbook.")
            return
        path = paths[0]
        if not path.is_file() or path.suffix.lower() not in SUPPORTED_EXCEL_SUFFIXES:
            self.selection_rejected.emit("Only .xlsx and .xlsm files are supported.")
            return
        self.file_selected.emit(path)
        event.acceptProposedAction()
