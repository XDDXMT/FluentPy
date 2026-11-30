"""Make sure the native spin box editor remains usable with Fluent steppers."""

import os
import unittest

from fluentpy import DoubleSpinBox, SpinBox, theme
from fluentpy.qt import QtCore, QtGui, QtWidgets

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")


class SpinBoxTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QtWidgets.QApplication.instance() or QtWidgets.QApplication([])

    def setUp(self):
        self.original_mode = theme.mode
        self.window = QtWidgets.QWidget()
        self.window.setAttribute(QtCore.Qt.WidgetAttribute.WA_DontShowOnScreen)
        self.layout = QtWidgets.QVBoxLayout(self.window)
        self.window.show()

    def tearDown(self):
        self.window.close()
        self.window.deleteLater()
        self.app.sendPostedEvents(None, QtCore.QEvent.Type.DeferredDelete)
        theme.set_mode(self.original_mode)
        self.app.processEvents()

    def test_editor_has_room_for_the_value_after_theme_changes_and_resize(self):
        spins = (SpinBox(), DoubleSpinBox())
        for spin in spins:
            spin.setValue(35)
            self.layout.addWidget(spin)

        for mode in ("dark", "light"):
            theme.set_mode(mode)
            for width in (120, 298):
                for spin in spins:
                    with self.subTest(mode=mode, width=width, widget=type(spin).__name__):
                        spin.setFixedWidth(width)
                        self.app.processEvents()
                        editor = spin.lineEdit()
                        margins = editor.textMargins()
                        text_width = (
                            editor.contentsRect().width() - margins.left() - margins.right()
                        )
                        self.assertGreater(
                            text_width, editor.fontMetrics().horizontalAdvance(editor.text())
                        )
                        self.assertLess(
                            editor.x() + editor.width() - margins.right(), spin._up_button.x()
                        )

    def test_values_can_be_typed_and_stepped(self):
        for spin, text, value in ((SpinBox(), "77", 77), (DoubleSpinBox(), "77.5", 77.5)):
            with self.subTest(widget=type(spin).__name__):
                self.layout.addWidget(spin)
                spin.setLocale(QtCore.QLocale.c())
                spin.setValue(35)
                self.app.processEvents()
                editor = spin.lineEdit()
                editor.setFocus()
                editor.selectAll()
                for char in text:
                    event = QtGui.QKeyEvent(
                        QtCore.QEvent.Type.KeyPress,
                        ord(char),
                        QtCore.Qt.KeyboardModifier.NoModifier,
                        char,
                    )
                    self.app.sendEvent(editor, event)
                spin.interpretText()
                self.assertEqual(spin.value(), value)
                spin._up_button.click()
                self.assertEqual(spin.value(), value + spin.singleStep())
