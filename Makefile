run: ui loading
	QT_SCALE_FACTOR=2 python main.py

ui:
	pyside6-uic main_window.ui -o ui_mainwindow.py

music.sqlite:
	sqlite3 music.sqlite < create_tables.sql

loading: music.sqlite
	sqlite3 music.sqlite < data_loading.sql
