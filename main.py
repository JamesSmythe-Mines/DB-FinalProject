import sys
from PySide6.QtCore import QDate, QItemSelection, QModelIndex, QPersistentModelIndex, QSize, Qt, Signal, Slot, QAbstractTableModel
from PySide6.QtWidgets import QApplication, QMainWindow, QSizePolicy, QHeaderView
from ui_mainwindow import Ui_MainWindow

from models import ChartOccurence, PlaylistItem, SortType, Song
import db


sortType: SortType = SortType.CHARTS

class FilterModel(QAbstractTableModel):
    def __init__(self):
        super().__init__()
        self._data = []
        self._selected: None | Song = None

    def data(self, index, role : int = Qt.ItemDataRole.DisplayRole):
        if role == Qt.ItemDataRole.DisplayRole:
            match (index.column()):
                case 0:
                    return self._data[index.row()].title
                case 1:
                    return self._data[index.row()].artist
                case 2:
                    return self._data[index.row()].metric

    def set_data(self, data: list[Song]):
        self.layoutAboutToBeChanged.emit()
        self.modelAboutToBeReset.emit()

        self._data = data
        self.modelReset.emit()
        self.layoutChanged.emit()

    def headerData(self, section, orientation, role : int = Qt.ItemDataRole.DisplayRole):
        if role != Qt.ItemDataRole.DisplayRole:
            return None
        if orientation == Qt.Orientation.Horizontal:
            if section == 2:
                return str(sortType)
            else:
                return ("Title", "Artist")[section]
        else:
            return f"{section+1}"

    def rowCount(self, parent : "QModelIndex | QPersistentModelIndex" = QModelIndex()):
        return len(self._data)

    def columnCount(self, parent : "QModelIndex | QPersistentModelIndex" = QModelIndex()):
        return 3 if sortType in [
            SortType.CHARTS, SortType.MOST_CHARTS_IN_A_ROW, SortType.YEARS_CHARTED, SortType.TOP_CHARTED, SortType.POINTS
        ] else 2

    selectionChanged = Signal(int)

    @Slot(QItemSelection, QItemSelection)
    def update_selected_song(self, selected: QModelIndex, deselected: QModelIndex):
        self._selected = self._data[selected.row()]
        self.selectionChanged.emit(self._selected.id)


class RankModel(QAbstractTableModel):
    def __init__(self):
        super().__init__()
        self._data: list[ChartOccurence] = []

    def set_data(self, data: list[ChartOccurence]):
        self.layoutAboutToBeChanged.emit()
        self._data = data
        self.layoutChanged.emit()

    def data(self, index, role : int = Qt.ItemDataRole.DisplayRole):
        if role == Qt.ItemDataRole.DisplayRole:
            return self._data[index.row()].__dict__.get("date" if index.column() == 0 else "rank", "Uh-oh")

    def headerData(self, section, orientation, role : int = Qt.ItemDataRole.DisplayRole):
        if role != Qt.ItemDataRole.DisplayRole:
            return None
        if orientation == Qt.Orientation.Horizontal:
            return ("Date", "Ranking")[section]
        else:
            return f"{section+1}"

    def rowCount(self, parent : "QModelIndex | QPersistentModelIndex" = QModelIndex()):
        return len(self._data)

    def columnCount(self, parent : "QModelIndex | QPersistentModelIndex" = QModelIndex()):
        return 2

class PlaylistModel(QAbstractTableModel):
    def __init__(self):
        super().__init__()
        self._data: list[PlaylistItem|None] = []

    def set_data(self, data: list[PlaylistItem]):
        self.layoutAboutToBeChanged.emit()

        self._data = []

        for item in data:
            while item.seqNum-1 >= len(self._data):
                self._data.append(None)
            self._data[item.seqNum-1] = item

        self.layoutChanged.emit()

    def data(self, index, role : int = Qt.ItemDataRole.DisplayRole):
        if role == Qt.ItemDataRole.DisplayRole:
            if index.column() == 0:
                return self._data[index.row()].song.title
            elif index.column() == 1:
                return self._data[index.row()].song.artist

    def headerData(self, section, orientation, role : int = Qt.ItemDataRole.DisplayRole):
        if role != Qt.ItemDataRole.DisplayRole:
            return None
        if orientation == Qt.Orientation.Horizontal:
            return ("Song Title", "Artist")[section]
        else:
            return f"{section+1}"

    def rowCount(self, parent : "QModelIndex | QPersistentModelIndex" = QModelIndex()):
        return len(self._data)

    def columnCount(self, parent : "QModelIndex | QPersistentModelIndex" = QModelIndex()):
        return 2

    selectionChanged = Signal(int)

    @Slot(QItemSelection, QItemSelection)
    def update_selection(self, selected: QModelIndex, deselected: QModelIndex):
        self._selected = self._data[selected.row()]
        if self._selected is not None:
            self.selectionChanged.emit(self._selected.seqNum)


def nullish(x:str) -> str | None:
    return None if len(x) == 0 else x

class MainWindow(QMainWindow):
    current_selection: Song | None
    playlist_selection: PlaylistItem | None
    playlist: list[PlaylistItem]

    def __init__(self):
        super(MainWindow, self).__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.ui.sort_tabs.currentChanged.connect(self.my_update_size_signal)
        self.ui.sort_tabs.setCurrentIndex(0)

        # Date Setup
        start, end = db.get_date_range()
        self.minDate, self.maxDate = [x.isoformat() for x in (start, end)]
        start, end = QDate(start), QDate(end)
        self.ui.date_filter_start.setDate(start)
        self.ui.date_filter_start.setMinimumDate(start)
        self.ui.date_filter_start.setMaximumDate(end)
        self.ui.date_filter_end.setDate(end)
        self.ui.date_filter_end.setMinimumDate(start)
        self.ui.date_filter_end.setMaximumDate(end)

        self.setup_tables()

        self.ui.submit_button.clicked.connect(self.refresh_data)
        self.ui.add_to_playlist.clicked.connect(self.add_to_playlist)
        self.ui.playlist_delete_button.clicked.connect(self.playlist_delete)
        self.ui.playlist_moveup_button.clicked.connect(self.playlist_up)
        self.ui.playlist_movedown_button.clicked.connect(self.playlist_down)


    def get_sort_type(self):
        return SortType(self.ui.select_sort_mode.currentIndex()+1)

    def get_sort_order(self):
        return self.ui.select_sort_order.currentIndex() == 1

    @Slot(int)
    def select_playlist_item(self, seqNum: int):
        self.ui.playlist_delete_button.setEnabled(True)
        self.ui.playlist_movedown_button.setEnabled(True)
        self.ui.playlist_moveup_button.setEnabled(True)
        self.playlist_selection = [x for x in self.playlist if x.seqNum == seqNum][0]
        self.song_selected(self.playlist_selection.song.id)


    @Slot()
    def playlist_delete(self):
        if (self.playlist_selection is not None):
            db.remove_from_playlist(self.playlist_selection.seqNum)
            self.refresh_playlist()

    @Slot()
    def playlist_up(self):
        if (self.playlist_selection is not None):
            db.move_up_in_playlist(self.playlist_selection.seqNum)
            self.refresh_playlist()
            self.ui.playlist_table.selectRow(self.playlist_selection.seqNum-2)
    @Slot()
    def playlist_down(self):
        if (self.playlist_selection is not None):
            db.move_down_in_playlist(self.playlist_selection.seqNum)
            self.refresh_playlist()
            self.ui.playlist_table.selectRow(self.playlist_selection.seqNum)

    @Slot()
    def add_to_playlist(self):
        if self.current_selection:
            db.add_to_playlist(self.current_selection.id)
        self.refresh_playlist()

    @Slot()
    def refresh_playlist(self):
        self.playlist = db.get_playlist()
        self.pm.set_data(self.playlist)

    @Slot()
    def refresh_data(self):
        global sortType
        self.current_selection = None
        sortType = self.get_sort_type()
        match (self.ui.sort_tabs.currentIndex()):
            case (0): # Normal
                start:str|None = self.ui.date_filter_start.date().toPython().isoformat()
                end:str|None = self.ui.date_filter_end.date().toPython().isoformat()

                if start == self.minDate:
                    start = None
                if end == self.maxDate:
                    end = None

                top = int(self.ui.select_filter_top.currentText())
                if top == 100:
                    top = None

                self.fm.set_data(db.filter_search(
                    sortType = sortType,
                    sortIncreasing = self.get_sort_order(),
                    top = top,
                    startDate = start,
                    endDate = end,
                    artist = nullish(self.ui.text_artist.text()),
                    features = self.ui.check_artist_feat.isChecked(),
                    title = nullish(self.ui.text_title.text()),
                ))
            case (1): # NHW
                self.fm.set_data(db.n_hit_wonders(
                    sortType = sortType,
                    sortIncreasing = self.get_sort_order(),
                    n = int(self.ui.select_nhit.value()),
                ))
            case (2): # OTD
                self.fm.set_data(db.on_this_day(
                    sortType = sortType,
                    sortIncreasing = self.get_sort_order(),
                    yearsAgo = int(self.ui.select_otd.currentText()),
                ))
            case _:
                print(f"Unknown search type {self.ui.sort_tabs.currentIndex()}")
                exit(1)

    def setup_tables(self):
        self.fm = FilterModel()
        self.ui.filter_table.setModel(self.fm)

        self.ui.filter_table.selectionModel().currentChanged.connect(self.fm.update_selected_song)
        self.fm.selectionChanged.connect(self.song_selected)
        self.refresh_data()

        self.rm = RankModel()
        self.ui.main_table.setModel(self.rm)

        self.pm = PlaylistModel()
        self.ui.playlist_table.setModel(self.pm)

        self.ui.playlist_table.selectionModel().currentChanged.connect(self.pm.update_selection)
        self.pm.selectionChanged.connect(self.select_playlist_item)
        self.refresh_playlist()

        self.ui.filter_table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.ui.main_table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.ui.playlist_table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)

    @Slot(int)
    def song_selected(self, song_id: int):
        self.current_selection = db.get_song_details(song_id)
        self.ui.label_title_main.setEnabled(True)
        self.ui.label_artist_main.setEnabled(True)
        self.ui.add_to_playlist.setEnabled(True)
        self.ui.label_title_main.setText("Title: " + self.current_selection.title)
        self.ui.label_artist_main.setText("By: " + self.current_selection.artist + ", Feat: " + ", ".join(self.current_selection.features))
        self.rm.set_data(self.current_selection.charts)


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
