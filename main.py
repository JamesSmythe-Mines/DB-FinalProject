import sys
from PySide6.QtCore import QItemSelection, QModelIndex, QPersistentModelIndex, QSize, Qt, Signal, Slot, QAbstractTableModel
from PySide6.QtWidgets import QApplication, QMainWindow, QSizePolicy
from ui_mainwindow import Ui_MainWindow


data = [
    ("Title1", "Arist1"),
    ("Title2", "Arist2"),
    ("Title3", "Arist3"),
]

class FilterModel(QAbstractTableModel):
    def __init__(self, data):
        super().__init__()
        self._data = data
        self._selected = None

    def data(self, index, role : int = Qt.ItemDataRole.DisplayRole):
        if role == Qt.ItemDataRole.DisplayRole:
            return self._data[index.row()][index.column()]


    def headerData(self, section, orientation, role : int = Qt.ItemDataRole.DisplayRole):
        if role != Qt.ItemDataRole.DisplayRole:
            return None
        if orientation == Qt.Orientation.Horizontal:
            return ("Title", "Artist")[section]
        else:
            return f"{section}"

    def rowCount(self, parent : "QModelIndex | QPersistentModelIndex" = QModelIndex()):
        return len(self._data)

    def columnCount(self, parent : "QModelIndex | QPersistentModelIndex" = QModelIndex()):
        return len(self._data[0])

    selectionChanged = Signal(str,str)

    @Slot(QItemSelection, QItemSelection)
    def update_selected_song(self, selected: QModelIndex, deselected: QModelIndex):
        self._selected = data[selected.row()]
        self.selectionChanged.emit(*self._selected)



def test() -> QSize:
    return QSize(100, 100)

class MainWindow(QMainWindow):
    def __init__(self):
        super(MainWindow, self).__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.ui.sort_tabs.currentChanged.connect(self.my_update_size_signal)
        self.ui.sort_tabs.setCurrentIndex(0)
        self.setup_tables()

    def setup_tables(self):
        fm = FilterModel(data)
        self.ui.filter_table.setModel(fm)
        self.ui.filter_table.selectionModel().currentChanged.connect(fm.update_selected_song)
        fm.selectionChanged.connect(self.song_selected)

    @Slot(str,str)
    def song_selected(self, title: str, artist: str):
        self.ui.label_title_main.setText("Title: " + title)
        self.ui.label_artist_main.setText("By: " + artist)

    @Slot(int)
    def my_update_size_signal(self, index: int):
        for i in range(self.ui.sort_tabs.count()):
            w = self.ui.sort_tabs.widget(i)
            if w is None:
                continue
            if (i == index):
                w.setSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred)
            else:
                w.setSizePolicy(QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Ignored)


        self.ui.sort_tabs.setFixedHeight(self.ui.sort_tabs.minimumSizeHint().height())

if __name__ == "__main__":
    app = QApplication(sys.argv)

    window = MainWindow()
    window.show()

    sys.exit(app.exec())
