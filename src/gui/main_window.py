"""Public UI prototype with the proprietary Core replaced by a demo boundary."""

from pathlib import Path

from PySide6.QtWidgets import (
    QDoubleSpinBox,
    QFileDialog,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMainWindow,
    QMessageBox,
    QPlainTextEdit,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from application import generate_termination
from core.interface import GenerationRequest
from gui.drop_area import ExcelDropArea, SUPPORTED_EXCEL_SUFFIXES


DEFAULT_OUTPUT_DIR = Path("local/output")


class MainWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.io_path: Path | None = None
        self.output_dir = DEFAULT_OUTPUT_DIR
        self.setWindowTitle("List Engineering Automation")
        self.resize(760, 600)
        self.setMinimumSize(640, 520)
        self._build_ui()
        self._apply_styling()
        self._log("INFO", "Ready — public UI prototype")

    def _build_ui(self) -> None:
        central = QWidget()
        root = QVBoxLayout(central)
        root.setContentsMargins(24, 20, 24, 20)
        root.setSpacing(16)
        title = QLabel("List Engineering Automation")
        title.setObjectName("titleLabel")
        root.addWidget(title)
        root.addWidget(self._create_input_group())
        root.addWidget(self._create_spare_group())
        root.addWidget(self._create_output_group())

        buttons = QHBoxLayout()
        buttons.addStretch()
        validate = QPushButton("Validate")
        validate.clicked.connect(self._on_validate)
        generate = QPushButton("Generate Demo")
        generate.setDefault(True)
        generate.clicked.connect(self._on_generate)
        buttons.addWidget(validate)
        buttons.addWidget(generate)
        root.addLayout(buttons)

        log_group = QGroupBox("Status / Log")
        log_layout = QVBoxLayout(log_group)
        self.log_view = QPlainTextEdit()
        self.log_view.setReadOnly(True)
        log_layout.addWidget(self.log_view)
        root.addWidget(log_group, 1)
        self.setCentralWidget(central)

    def _create_input_group(self) -> QGroupBox:
        group = QGroupBox("I/O List")
        group.setMinimumHeight(190)
        layout = QVBoxLayout(group)
        self.drop_area = ExcelDropArea()
        self.drop_area.file_selected.connect(self._set_io_path)
        self.drop_area.selection_rejected.connect(self._show_error)
        self.io_field = QLineEdit()
        self.io_field.setReadOnly(True)
        self.io_field.setPlaceholderText("No file selected")
        browse = QPushButton("Browse")
        browse.clicked.connect(self._browse_input)
        row = QHBoxLayout()
        row.addWidget(self.io_field, 1)
        row.addWidget(browse)
        layout.addWidget(self.drop_area)
        layout.addLayout(row)
        return group

    def _create_spare_group(self) -> QGroupBox:
        group = QGroupBox("Example spare ratio")
        group.setFixedHeight(72)
        layout = QHBoxLayout(group)
        layout.addWidget(QLabel("Configurable demo value (not an Engineering standard)"), 1)
        self.spare_input = QDoubleSpinBox()
        self.spare_input.setRange(0, 100)
        self.spare_input.setSuffix(" %")
        self.spare_input.setValue(10)
        layout.addWidget(self.spare_input)
        return group

    def _create_output_group(self) -> QGroupBox:
        group = QGroupBox("Output directory")
        group.setFixedHeight(72)
        layout = QHBoxLayout(group)
        self.output_field = QLineEdit(str(self.output_dir))
        self.output_field.setReadOnly(True)
        browse = QPushButton("Browse")
        browse.clicked.connect(self._browse_output)
        layout.addWidget(self.output_field, 1)
        layout.addWidget(browse)
        return group

    def _browse_input(self) -> None:
        selected, _ = QFileDialog.getOpenFileName(self, "Select workbook", "", "Excel (*.xlsx *.xlsm)")
        if selected:
            self._set_io_path(Path(selected))

    def _browse_output(self) -> None:
        selected = QFileDialog.getExistingDirectory(self, "Select output directory", str(self.output_dir))
        if selected:
            self.output_dir = Path(selected)
            self.output_field.setText(self.output_dir.name or str(self.output_dir))

    def _set_io_path(self, path: Path) -> None:
        self.io_path = path
        self.drop_area.set_selected_file(path)
        self.io_field.setText(path.name)
        self._log("INFO", f"Selected input: {path.name}")

    def _show_error(self, message: str) -> None:
        self._log("ERROR", message)
        QMessageBox.warning(self, "Selection error", message)

    def _validate_inputs(self) -> bool:
        valid = True
        if self.io_path is None or not self.io_path.is_file():
            self._log("ERROR", "Select an existing I/O workbook.")
            valid = False
        elif self.io_path.suffix.lower() not in SUPPORTED_EXCEL_SUFFIXES:
            self._log("ERROR", "Unsupported workbook format.")
            valid = False
        else:
            self._log("INFO", "I/O workbook validated")
        self._log("SUCCESS" if valid else "ERROR", "Validation completed")
        return valid

    def _on_validate(self) -> None:
        self._validate_inputs()

    def _on_generate(self) -> None:
        if not self._validate_inputs():
            return
        assert self.io_path is not None
        result = generate_termination(
            GenerationRequest(self.io_path, self.output_dir, self.spare_input.value())
        )
        self._log("DEMO", result.message)

    def _log(self, level: str, message: str) -> None:
        self.log_view.appendPlainText(f"[{level}] {message}")

    def _apply_styling(self) -> None:
        self.setStyleSheet("""
            QMainWindow { background: #f4f6f8; }
            QWidget { font-family: "Segoe UI"; font-size: 10pt; }
            QLabel#titleLabel { font-size: 18pt; font-weight: 600; color: #17324d; }
            QGroupBox { font-weight: 600; margin-top: 10px; }
            QGroupBox::title { subcontrol-origin: margin; left: 10px; padding: 0 4px; }
            QFrame#excelDropArea { background: white; border: 1px dashed #8795a5; border-radius: 5px; }
            QLineEdit, QPlainTextEdit { background: white; }
            QPushButton { min-height: 28px; padding: 2px 14px; }
        """)
