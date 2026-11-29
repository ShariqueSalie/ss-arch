"""Runtime SalieOS branding layer for the packaged Enigmars Utils app.

This is a user-level patch: it never modifies /usr or the installed package.
It rewrites text as Qt widgets receive it, so every label, button, tooltip and
dialog is branded SalieOS without changing functional package identifiers.
"""

from __future__ import annotations

# Display-only rewrites. Order matters: longer phrases first.
_DISPLAY = (
    ("https://github.com/enigmars-project/EnigmarsOS/issues", "https://github.com/ShariqueSalie/ss-arch/issues"),
    ("https://github.com/enigmars-project/EnigmarsOS", "https://github.com/ShariqueSalie/ss-arch"),
    ("https://github.com/enigmars-project/enigmars-utils", "https://github.com/ShariqueSalie/ss-arch"),
    ("https://github.com/enigmars-project/enigmars-util", "https://github.com/ShariqueSalie/ss-arch"),
    ("https://enigmarsos.rishispace.dev/changelog", "https://github.com/ShariqueSalie/ss-arch"),
    ("https://enigmarsos.rishispace.dev/docs", "https://github.com/ShariqueSalie/ss-arch"),
    ("https://enigmarsos.rishispace.dev", "https://github.com/ShariqueSalie/ss-arch"),
    ("Enigmars Utils", "Salie Utils"),
    ("Enigmars Util", "Salie Utils"),
    ("Enigmars Packages", "Salie Packages"),
    ("Enigmars Pkgs", "Salie Pkgs"),
    ("EnigmarsOS", "SalieOS"),
    ("Enigmars", "Salie"),
    ("enigmars-project", "ShariqueSalie"),
    ("enigmars-extras", "Salie Packages repo"),
    ("enigmars-utils", "Salie Utils"),
    ("enigmars-util", "Salie Utils"),
)

# For command logs, only rewrite the capitalized product name. Package names
# such as linux-enigmarsos and enigmars-extras stay accurate.
_LOG = (
    ("Enigmars Utils", "Salie Utils"),
    ("Enigmars Util", "Salie Utils"),
    ("Enigmars Packages", "Salie Packages"),
    ("Enigmars Pkgs", "Salie Pkgs"),
    ("EnigmarsOS", "SalieOS"),
    ("Enigmars", "Salie"),
)

_PATCHED = "__salie_patched__"


def _apply(value: object, rules: tuple[tuple[str, str], ...]) -> object:
    if not isinstance(value, str):
        return value
    for old, new in rules:
        value = value.replace(old, new)
    return value


def display(value: object) -> object:
    return _apply(value, _DISPLAY)


def log(value: object) -> object:
    return _apply(value, _LOG)


def _wrap(cls: type, name: str, cleaner) -> None:
    original = getattr(cls, name, None)
    if original is None or getattr(original, _PATCHED, False):
        return

    def patched(self, *args, _original=original, _clean=cleaner, **kwargs):
        args = tuple(_clean(a) for a in args)
        kwargs = {k: _clean(v) for k, v in kwargs.items()}
        return _original(self, *args, **kwargs)

    patched.__name__ = name
    patched.__qualname__ = f"{cls.__name__}.{name}"
    setattr(patched, _PATCHED, True)
    setattr(cls, name, patched)


def _wrap_static(cls: type, name: str, cleaner) -> None:
    original = getattr(cls, name, None)
    if original is None or getattr(original, _PATCHED, False):
        return

    def patched(*args, _original=original, _clean=cleaner, **kwargs):
        args = tuple(_clean(a) for a in args)
        kwargs = {k: _clean(v) for k, v in kwargs.items()}
        return _original(*args, **kwargs)

    patched.__name__ = name
    patched.__qualname__ = f"{cls.__name__}.{name}"
    setattr(patched, _PATCHED, True)
    setattr(cls, name, staticmethod(patched))


def install() -> None:
    from PySide6 import QtCore, QtGui, QtWidgets

    # Application/window metadata (static Qt methods).
    for cls in (QtCore.QCoreApplication, QtGui.QGuiApplication):
        _wrap_static(cls, "setApplicationName", display)
        _wrap_static(cls, "setApplicationDisplayName", display)
        _wrap_static(cls, "setOrganizationName", display)

    _wrap(QtWidgets.QWidget, "setWindowTitle", display)
    _wrap(QtWidgets.QWidget, "setToolTip", display)
    _wrap(QtWidgets.QWidget, "setStatusTip", display)
    _wrap(QtWidgets.QWidget, "setWhatsThis", display)
    _wrap(QtWidgets.QWidget, "setAccessibleName", display)
    _wrap(QtWidgets.QWidget, "setAccessibleDescription", display)

    # Text-bearing widgets and their constructors.
    for cls in (
        QtWidgets.QLabel,
        QtWidgets.QPushButton,
        QtWidgets.QToolButton,
        QtWidgets.QCheckBox,
        QtWidgets.QRadioButton,
        QtWidgets.QCommandLinkButton,
    ):
        _wrap(cls, "__init__", display)
        _wrap(cls, "setText", display)

    _wrap(QtWidgets.QLineEdit, "setText", display)
    _wrap(QtWidgets.QLineEdit, "setPlaceholderText", display)

    _wrap(QtWidgets.QComboBox, "addItem", display)
    _wrap(QtWidgets.QComboBox, "insertItem", display)
    _wrap(QtWidgets.QComboBox, "setItemText", display)

    def _add_items(self, items, *args, _original=QtWidgets.QComboBox.addItems, **kwargs):
        if isinstance(items, (list, tuple)):
            items = [display(i) for i in items]
        return _original(self, items, *args, **kwargs)

    if not getattr(QtWidgets.QComboBox.addItems, _PATCHED, False):
        setattr(_add_items, _PATCHED, True)
        QtWidgets.QComboBox.addItems = _add_items

    for cls in (QtWidgets.QTableWidgetItem, QtWidgets.QListWidgetItem, QtWidgets.QTreeWidgetItem):
        _wrap(cls, "__init__", display)
        _wrap(cls, "setText", display)
        _wrap(cls, "setToolTip", display)

    for cls in (QtWidgets.QPlainTextEdit, QtWidgets.QTextEdit):
        # Logs keep real package/command names; only product branding changes.
        _wrap(cls, "setPlainText", log)
        _wrap(cls, "appendPlainText", log)
        _wrap(cls, "append", log)
        _wrap(cls, "setHtml", log)
        _wrap(cls, "setPlaceholderText", display)

    _wrap(QtWidgets.QMessageBox, "__init__", display)
    _wrap(QtWidgets.QMessageBox, "setText", display)
    _wrap(QtWidgets.QMessageBox, "setInformativeText", display)
    _wrap(QtWidgets.QMessageBox, "setDetailedText", log)
    for name in ("information", "warning", "critical", "question", "about"):
        _wrap_static(QtWidgets.QMessageBox, name, display)

    _wrap(QtGui.QAction, "__init__", display)
    _wrap(QtGui.QAction, "setText", display)
    _wrap(QtGui.QAction, "setIconText", display)
    _wrap(QtGui.QAction, "setToolTip", display)
    _wrap(QtGui.QAction, "setStatusTip", display)
