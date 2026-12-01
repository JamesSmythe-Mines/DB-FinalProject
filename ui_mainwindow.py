# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main_window.ui'
##
## Created by: Qt User Interface Compiler version 6.12.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QAbstractItemView, QAbstractScrollArea, QApplication, QCheckBox,
    QComboBox, QDateEdit, QGroupBox, QHBoxLayout,
    QHeaderView, QLabel, QLineEdit, QMainWindow,
    QMenu, QMenuBar, QPushButton, QSizePolicy,
    QSpacerItem, QSpinBox, QStatusBar, QTabWidget,
    QTableView, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1144, 690)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.horizontalLayout_10 = QHBoxLayout(self.centralwidget)
        self.horizontalLayout_10.setObjectName(u"horizontalLayout_10")
        self.sort_filter_panel = QVBoxLayout()
        self.sort_filter_panel.setObjectName(u"sort_filter_panel")
        self.sort_tabs = QTabWidget(self.centralwidget)
        self.sort_tabs.setObjectName(u"sort_tabs")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.sort_tabs.sizePolicy().hasHeightForWidth())
        self.sort_tabs.setSizePolicy(sizePolicy)
        self.sort_tabs.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.sort_tabs.setTabPosition(QTabWidget.TabPosition.North)
        self.tab_search = QWidget()
        self.tab_search.setObjectName(u"tab_search")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Minimum)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.tab_search.sizePolicy().hasHeightForWidth())
        self.tab_search.setSizePolicy(sizePolicy1)
        self.verticalLayout_5 = QVBoxLayout(self.tab_search)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.verticalGroupBox = QGroupBox(self.tab_search)
        self.verticalGroupBox.setObjectName(u"verticalGroupBox")
        self.verticalLayout = QVBoxLayout(self.verticalGroupBox)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(-1, 5, -1, -1)
        self.horiz_title = QHBoxLayout()
        self.horiz_title.setObjectName(u"horiz_title")
        self.label_title = QLabel(self.verticalGroupBox)
        self.label_title.setObjectName(u"label_title")

        self.horiz_title.addWidget(self.label_title)

        self.text_title = QLineEdit(self.verticalGroupBox)
        self.text_title.setObjectName(u"text_title")

        self.horiz_title.addWidget(self.text_title)


        self.verticalLayout.addLayout(self.horiz_title)

        self.horiz_artist = QHBoxLayout()
        self.horiz_artist.setObjectName(u"horiz_artist")
        self.label_artist = QLabel(self.verticalGroupBox)
        self.label_artist.setObjectName(u"label_artist")

        self.horiz_artist.addWidget(self.label_artist)

        self.text_artist = QLineEdit(self.verticalGroupBox)
        self.text_artist.setObjectName(u"text_artist")

        self.horiz_artist.addWidget(self.text_artist)

        self.check_artist_feat = QCheckBox(self.verticalGroupBox)
        self.check_artist_feat.setObjectName(u"check_artist_feat")

        self.horiz_artist.addWidget(self.check_artist_feat)


        self.verticalLayout.addLayout(self.horiz_artist)


        self.verticalLayout_5.addWidget(self.verticalGroupBox)

        self.group_filter = QGroupBox(self.tab_search)
        self.group_filter.setObjectName(u"group_filter")
        self.horizontalLayout_2 = QHBoxLayout(self.group_filter)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.date_filter_start = QDateEdit(self.group_filter)
        self.date_filter_start.setObjectName(u"date_filter_start")
        self.date_filter_start.setDate(QDate(1959, 1, 1))

        self.horizontalLayout_2.addWidget(self.date_filter_start)

        self.label_filter_range = QLabel(self.group_filter)
        self.label_filter_range.setObjectName(u"label_filter_range")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Preferred)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.label_filter_range.sizePolicy().hasHeightForWidth())
        self.label_filter_range.setSizePolicy(sizePolicy2)

        self.horizontalLayout_2.addWidget(self.label_filter_range)

        self.date_filter_end = QDateEdit(self.group_filter)
        self.date_filter_end.setObjectName(u"date_filter_end")
        self.date_filter_end.setDate(QDate(2026, 1, 1))

        self.horizontalLayout_2.addWidget(self.date_filter_end)

        self.label = QLabel(self.group_filter)
        self.label.setObjectName(u"label")
        sizePolicy2.setHeightForWidth(self.label.sizePolicy().hasHeightForWidth())
        self.label.setSizePolicy(sizePolicy2)

        self.horizontalLayout_2.addWidget(self.label)

        self.select_filter_top = QComboBox(self.group_filter)
        self.select_filter_top.addItem("")
        self.select_filter_top.addItem("")
        self.select_filter_top.addItem("")
        self.select_filter_top.addItem("")
        self.select_filter_top.addItem("")
        self.select_filter_top.addItem("")
        self.select_filter_top.setObjectName(u"select_filter_top")

        self.horizontalLayout_2.addWidget(self.select_filter_top)


        self.verticalLayout_5.addWidget(self.group_filter)

        self.sort_tabs.addTab(self.tab_search, "")
        self.tab_nhit = QWidget()
        self.tab_nhit.setObjectName(u"tab_nhit")
        sizePolicy1.setHeightForWidth(self.tab_nhit.sizePolicy().hasHeightForWidth())
        self.tab_nhit.setSizePolicy(sizePolicy1)
        self.horizontalLayout = QHBoxLayout(self.tab_nhit)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.label_nhit = QLabel(self.tab_nhit)
        self.label_nhit.setObjectName(u"label_nhit")
        sizePolicy3 = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Minimum)
        sizePolicy3.setHorizontalStretch(0)
        sizePolicy3.setVerticalStretch(0)
        sizePolicy3.setHeightForWidth(self.label_nhit.sizePolicy().hasHeightForWidth())
        self.label_nhit.setSizePolicy(sizePolicy3)

        self.horizontalLayout.addWidget(self.label_nhit)

        self.select_nhit = QSpinBox(self.tab_nhit)
        self.select_nhit.setObjectName(u"select_nhit")
        sizePolicy4 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)
        sizePolicy4.setHorizontalStretch(0)
        sizePolicy4.setVerticalStretch(0)
        sizePolicy4.setHeightForWidth(self.select_nhit.sizePolicy().hasHeightForWidth())
        self.select_nhit.setSizePolicy(sizePolicy4)
        self.select_nhit.setMinimum(1)
        self.select_nhit.setMaximum(20)

        self.horizontalLayout.addWidget(self.select_nhit)

        self.sort_tabs.addTab(self.tab_nhit, "")
        self.tab_otd = QWidget()
        self.tab_otd.setObjectName(u"tab_otd")
        sizePolicy1.setHeightForWidth(self.tab_otd.sizePolicy().hasHeightForWidth())
        self.tab_otd.setSizePolicy(sizePolicy1)
        self.horizontalLayout_6 = QHBoxLayout(self.tab_otd)
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.label_otd = QLabel(self.tab_otd)
        self.label_otd.setObjectName(u"label_otd")
        sizePolicy2.setHeightForWidth(self.label_otd.sizePolicy().hasHeightForWidth())
        self.label_otd.setSizePolicy(sizePolicy2)

        self.horizontalLayout_6.addWidget(self.label_otd)

        self.select_otd = QComboBox(self.tab_otd)
        self.select_otd.addItem("")
        self.select_otd.addItem("")
        self.select_otd.addItem("")
        self.select_otd.addItem("")
        self.select_otd.addItem("")
        self.select_otd.addItem("")
        self.select_otd.addItem("")
        self.select_otd.addItem("")
        self.select_otd.addItem("")
        self.select_otd.setObjectName(u"select_otd")

        self.horizontalLayout_6.addWidget(self.select_otd)

        self.sort_tabs.addTab(self.tab_otd, "")

        self.sort_filter_panel.addWidget(self.sort_tabs)

        self.group_sort = QGroupBox(self.centralwidget)
        self.group_sort.setObjectName(u"group_sort")
        self.horizontalLayout_3 = QHBoxLayout(self.group_sort)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.select_sort_mode = QComboBox(self.group_sort)
        self.select_sort_mode.addItem("")
        self.select_sort_mode.addItem("")
        self.select_sort_mode.addItem("")
        self.select_sort_mode.addItem("")
        self.select_sort_mode.addItem("")
        self.select_sort_mode.addItem("")
        self.select_sort_mode.addItem("")
        self.select_sort_mode.setObjectName(u"select_sort_mode")
        sizePolicy5 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
        sizePolicy5.setHorizontalStretch(0)
        sizePolicy5.setVerticalStretch(0)
        sizePolicy5.setHeightForWidth(self.select_sort_mode.sizePolicy().hasHeightForWidth())
        self.select_sort_mode.setSizePolicy(sizePolicy5)

        self.horizontalLayout_3.addWidget(self.select_sort_mode)

        self.select_sort_order = QComboBox(self.group_sort)
        self.select_sort_order.addItem("")
        self.select_sort_order.addItem("")
        self.select_sort_order.setObjectName(u"select_sort_order")
        sizePolicy6 = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        sizePolicy6.setHorizontalStretch(0)
        sizePolicy6.setVerticalStretch(0)
        sizePolicy6.setHeightForWidth(self.select_sort_order.sizePolicy().hasHeightForWidth())
        self.select_sort_order.setSizePolicy(sizePolicy6)
        self.select_sort_order.setSizeAdjustPolicy(QComboBox.SizeAdjustPolicy.AdjustToContents)

        self.horizontalLayout_3.addWidget(self.select_sort_order)


        self.sort_filter_panel.addWidget(self.group_sort)

        self.submit_button = QPushButton(self.centralwidget)
        self.submit_button.setObjectName(u"submit_button")

        self.sort_filter_panel.addWidget(self.submit_button)

        self.filter_table = QTableView(self.centralwidget)
        self.filter_table.setObjectName(u"filter_table")
        sizePolicy7 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy7.setHorizontalStretch(0)
        sizePolicy7.setVerticalStretch(0)
        sizePolicy7.setHeightForWidth(self.filter_table.sizePolicy().hasHeightForWidth())
        self.filter_table.setSizePolicy(sizePolicy7)
        self.filter_table.setAlternatingRowColors(True)
        self.filter_table.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        self.filter_table.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.filter_table.setShowGrid(False)
        self.filter_table.setGridStyle(Qt.PenStyle.NoPen)

        self.sort_filter_panel.addWidget(self.filter_table)


        self.horizontalLayout_10.addLayout(self.sort_filter_panel)

        self.main_panel = QVBoxLayout()
        self.main_panel.setObjectName(u"main_panel")
        self.horiz_main_title = QHBoxLayout()
        self.horiz_main_title.setObjectName(u"horiz_main_title")
        self.label_title_main = QLabel(self.centralwidget)
        self.label_title_main.setObjectName(u"label_title_main")
        self.label_title_main.setEnabled(False)

        self.horiz_main_title.addWidget(self.label_title_main)

        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horiz_main_title.addItem(self.horizontalSpacer_2)

        self.add_to_playlist = QPushButton(self.centralwidget)
        self.add_to_playlist.setObjectName(u"add_to_playlist")
        self.add_to_playlist.setEnabled(False)

        self.horiz_main_title.addWidget(self.add_to_playlist)


        self.main_panel.addLayout(self.horiz_main_title)

        self.horiz_main_artist = QHBoxLayout()
        self.horiz_main_artist.setObjectName(u"horiz_main_artist")
        self.label_artist_main = QLabel(self.centralwidget)
        self.label_artist_main.setObjectName(u"label_artist_main")
        self.label_artist_main.setEnabled(False)
        sizePolicy2.setHeightForWidth(self.label_artist_main.sizePolicy().hasHeightForWidth())
        self.label_artist_main.setSizePolicy(sizePolicy2)

        self.horiz_main_artist.addWidget(self.label_artist_main)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horiz_main_artist.addItem(self.horizontalSpacer)


        self.main_panel.addLayout(self.horiz_main_artist)

        self.main_table = QTableView(self.centralwidget)
        self.main_table.setObjectName(u"main_table")
        self.main_table.setSizeAdjustPolicy(QAbstractScrollArea.SizeAdjustPolicy.AdjustIgnored)
        self.main_table.setSelectionMode(QAbstractItemView.SelectionMode.NoSelection)
        self.main_table.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)

        self.main_panel.addWidget(self.main_table)


        self.horizontalLayout_10.addLayout(self.main_panel)

        self.playlist_panel = QVBoxLayout()
        self.playlist_panel.setObjectName(u"playlist_panel")
        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.playlist_delete_button = QPushButton(self.centralwidget)
        self.playlist_delete_button.setObjectName(u"playlist_delete_button")
        self.playlist_delete_button.setEnabled(False)

        self.horizontalLayout_4.addWidget(self.playlist_delete_button)

        self.playlist_moveup_button = QPushButton(self.centralwidget)
        self.playlist_moveup_button.setObjectName(u"playlist_moveup_button")
        self.playlist_moveup_button.setEnabled(False)

        self.horizontalLayout_4.addWidget(self.playlist_moveup_button)

        self.playlist_movedown_button = QPushButton(self.centralwidget)
        self.playlist_movedown_button.setObjectName(u"playlist_movedown_button")
        self.playlist_movedown_button.setEnabled(False)

        self.horizontalLayout_4.addWidget(self.playlist_movedown_button)


        self.playlist_panel.addLayout(self.horizontalLayout_4)

        self.playlist_table = QTableView(self.centralwidget)
        self.playlist_table.setObjectName(u"playlist_table")
        self.playlist_table.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        self.playlist_table.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)

        self.playlist_panel.addWidget(self.playlist_table)


        self.horizontalLayout_10.addLayout(self.playlist_panel)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 1144, 22))
        self.menuPage_1 = QMenu(self.menubar)
        self.menuPage_1.setObjectName(u"menuPage_1")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)
        QWidget.setTabOrder(self.sort_tabs, self.text_title)
        QWidget.setTabOrder(self.text_title, self.text_artist)
        QWidget.setTabOrder(self.text_artist, self.check_artist_feat)
        QWidget.setTabOrder(self.check_artist_feat, self.date_filter_start)
        QWidget.setTabOrder(self.date_filter_start, self.date_filter_end)
        QWidget.setTabOrder(self.date_filter_end, self.select_filter_top)
        QWidget.setTabOrder(self.select_filter_top, self.select_sort_mode)
        QWidget.setTabOrder(self.select_sort_mode, self.select_sort_order)
        QWidget.setTabOrder(self.select_sort_order, self.submit_button)
        QWidget.setTabOrder(self.submit_button, self.filter_table)
        QWidget.setTabOrder(self.filter_table, self.add_to_playlist)
        QWidget.setTabOrder(self.add_to_playlist, self.main_table)
        QWidget.setTabOrder(self.main_table, self.playlist_table)
        QWidget.setTabOrder(self.playlist_table, self.playlist_delete_button)
        QWidget.setTabOrder(self.playlist_delete_button, self.playlist_moveup_button)
        QWidget.setTabOrder(self.playlist_moveup_button, self.playlist_movedown_button)
        QWidget.setTabOrder(self.playlist_movedown_button, self.select_otd)
        QWidget.setTabOrder(self.select_otd, self.select_nhit)

        self.menubar.addAction(self.menuPage_1.menuAction())

        self.retranslateUi(MainWindow)

        self.sort_tabs.setCurrentIndex(0)
        self.select_filter_top.setCurrentIndex(5)
        self.select_sort_order.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.verticalGroupBox.setTitle(QCoreApplication.translate("MainWindow", u"Search", None))
        self.label_title.setText(QCoreApplication.translate("MainWindow", u"Song Title", None))
        self.label_artist.setText(QCoreApplication.translate("MainWindow", u"Artists", None))
        self.check_artist_feat.setText(QCoreApplication.translate("MainWindow", u"Features", None))
        self.group_filter.setTitle(QCoreApplication.translate("MainWindow", u"Filter", None))
        self.date_filter_start.setDisplayFormat(QCoreApplication.translate("MainWindow", u"M/d/yyyy", None))
        self.label_filter_range.setText(QCoreApplication.translate("MainWindow", u" - ", None))
        self.date_filter_end.setDisplayFormat(QCoreApplication.translate("MainWindow", u"M/d/yyyy", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"Top:", None))
        self.select_filter_top.setItemText(0, QCoreApplication.translate("MainWindow", u"1", None))
        self.select_filter_top.setItemText(1, QCoreApplication.translate("MainWindow", u"5", None))
        self.select_filter_top.setItemText(2, QCoreApplication.translate("MainWindow", u"10", None))
        self.select_filter_top.setItemText(3, QCoreApplication.translate("MainWindow", u"25", None))
        self.select_filter_top.setItemText(4, QCoreApplication.translate("MainWindow", u"50", None))
        self.select_filter_top.setItemText(5, QCoreApplication.translate("MainWindow", u"100", None))

        self.sort_tabs.setTabText(self.sort_tabs.indexOf(self.tab_search), QCoreApplication.translate("MainWindow", u"Search", None))
        self.label_nhit.setText(QCoreApplication.translate("MainWindow", u"N=", None))
        self.sort_tabs.setTabText(self.sort_tabs.indexOf(self.tab_nhit), QCoreApplication.translate("MainWindow", u"N-hit-wonder", None))
        self.label_otd.setText(QCoreApplication.translate("MainWindow", u"Years ago:", None))
        self.select_otd.setItemText(0, QCoreApplication.translate("MainWindow", u"1", None))
        self.select_otd.setItemText(1, QCoreApplication.translate("MainWindow", u"2", None))
        self.select_otd.setItemText(2, QCoreApplication.translate("MainWindow", u"5", None))
        self.select_otd.setItemText(3, QCoreApplication.translate("MainWindow", u"10", None))
        self.select_otd.setItemText(4, QCoreApplication.translate("MainWindow", u"20", None))
        self.select_otd.setItemText(5, QCoreApplication.translate("MainWindow", u"30", None))
        self.select_otd.setItemText(6, QCoreApplication.translate("MainWindow", u"40", None))
        self.select_otd.setItemText(7, QCoreApplication.translate("MainWindow", u"50", None))
        self.select_otd.setItemText(8, QCoreApplication.translate("MainWindow", u"60", None))

        self.sort_tabs.setTabText(self.sort_tabs.indexOf(self.tab_otd), QCoreApplication.translate("MainWindow", u"On This Day", None))
        self.group_sort.setTitle(QCoreApplication.translate("MainWindow", u"Sort by", None))
        self.select_sort_mode.setItemText(0, QCoreApplication.translate("MainWindow", u"Number of Charts", None))
        self.select_sort_mode.setItemText(1, QCoreApplication.translate("MainWindow", u"Most Charts in a Row", None))
        self.select_sort_mode.setItemText(2, QCoreApplication.translate("MainWindow", u"Years Charted", None))
        self.select_sort_mode.setItemText(3, QCoreApplication.translate("MainWindow", u"Artist Name", None))
        self.select_sort_mode.setItemText(4, QCoreApplication.translate("MainWindow", u"Song Title", None))
        self.select_sort_mode.setItemText(5, QCoreApplication.translate("MainWindow", u"Top Charted Position", None))
        self.select_sort_mode.setItemText(6, QCoreApplication.translate("MainWindow", u"Points", None))

        self.select_sort_order.setItemText(0, QCoreApplication.translate("MainWindow", u"Decreasing", None))
        self.select_sort_order.setItemText(1, QCoreApplication.translate("MainWindow", u"Increasing", None))

        self.select_sort_order.setCurrentText(QCoreApplication.translate("MainWindow", u"Decreasing", None))
        self.submit_button.setText(QCoreApplication.translate("MainWindow", u"Submit Search", None))
        self.label_title_main.setText(QCoreApplication.translate("MainWindow", u"Title: SONG_TITLE", None))
        self.add_to_playlist.setText(QCoreApplication.translate("MainWindow", u"Add to playlist", None))
        self.label_artist_main.setText(QCoreApplication.translate("MainWindow", u"By: ARTIST [, featuring X, Y, and Z]", None))
        self.playlist_delete_button.setText(QCoreApplication.translate("MainWindow", u"Delete", None))
        self.playlist_moveup_button.setText(QCoreApplication.translate("MainWindow", u"Move Up", None))
        self.playlist_movedown_button.setText(QCoreApplication.translate("MainWindow", u"Move Down", None))
        self.menuPage_1.setTitle(QCoreApplication.translate("MainWindow", u"File", None))
    # retranslateUi

