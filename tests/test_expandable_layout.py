"""Layout during an expandable card animation in a scrollable form."""

import os
import sys
import unittest
from pathlib import Path

from fluentpy import ExpandableCardWidget, theme
from fluentpy.qt import QtCore, QtWidgets

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")


class ExpandableLayoutTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QtWidgets.QApplication.instance() or QtWidgets.QApplication([])

    def setUp(self):
        self.windows = []
        self.previous_mode = theme.mode
        self.previous_hook = sys.excepthook
        self.errors = []
        sys.excepthook = lambda kind, error, traceback: self.errors.append(str(error))

    def tearDown(self):
        for window in self.windows:
            window.close()
            window.deleteLater()
        self.app.sendPostedEvents(None, QtCore.QEvent.Type.DeferredDelete)
        theme.set_mode(self.previous_mode)
        self.app.processEvents()
        sys.excepthook = self.previous_hook
        self.assertEqual(self.errors, [])

    def show_window(self, window, width, height):
        self.windows.append(window)
        window.setAttribute(QtCore.Qt.WidgetAttribute.WA_DontShowOnScreen)
        window.resize(width, height)
        window.show()
        for _ in range(4):
            self.app.processEvents()

    def advance(self, card, elapsed):
        card._animation.setCurrentTime(elapsed)
        self.app.processEvents()

    def test_more_settings_keeps_its_top_aligned_during_the_reveal(self):
        examples = str(Path(__file__).resolve().parents[1] / "examples")
        sys.path.insert(0, examples)
        self.addCleanup(sys.path.remove, examples)
        from showcase import Showcase

        window = Showcase(dark=True, page="sliders", restore_preferences=False, startup=False)
        self.show_window(window, 1120, 700)
        card = window.slider_examples.advanced
        positions = [card.mapTo(window, QtCore.QPoint()).y()]
        for expanded in (True, False):
            card.set_expanded(expanded)
            for elapsed in range(0, card._animation.duration() + 10, 10):
                self.advance(card, elapsed)
                positions.append(card.mapTo(window, QtCore.QPoint()).y())
        self.assertLessEqual(max(positions) - min(positions), 1, positions)

    def test_overlapping_cards_restore_the_shared_parent_height(self):
        for delete_last in (False, True):
            with self.subTest(delete_last=delete_last):
                window = QtWidgets.QWidget()
                outer = QtWidgets.QVBoxLayout(window)
                column = QtWidgets.QWidget()
                column.setMinimumHeight(42)
                layout = QtWidgets.QVBoxLayout(column)
                outer.addWidget(column)
                first, last = ExpandableCardWidget(), ExpandableCardWidget()
                for card in (first, last):
                    body = QtWidgets.QLabel("Settings")
                    body.setFixedHeight(165)
                    card.body_layout.addWidget(body)
                    layout.addWidget(card)
                layout.addStretch()
                self.show_window(window, 450, 245)

                first.set_expanded(True)
                self.advance(first, 65)
                last.set_expanded(True)
                self.advance(last, 30)
                self.advance(first, first._animation.duration())
                self.assertGreater(column.minimumHeight(), 42)
                if delete_last:
                    last.deleteLater()
                    self.app.sendPostedEvents(None, QtCore.QEvent.Type.DeferredDelete)
                else:
                    self.advance(last, last._animation.duration())
                self.app.processEvents()
                self.app.processEvents()
                self.assertEqual(column.minimumHeight(), 42)
