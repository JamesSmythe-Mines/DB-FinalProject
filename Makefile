run: ui music.sqlite
	QT_SCALE_FACTOR=2 python main.py

# run `make ui` to create ui file
ui:
	pyside6-uic main_window.ui -o ui_mainwindow.py

# if music.sqlite doesn't exist, it'll be created automatically
music.sqlite:
	sqlite3 music.sqlite < create_tables.sql
	sqlite3 music.sqlite < data_loading.sql

# run `make load` to run data loading
load:
	sqlite3 music.sqlite < create_tables.sql
	sqlite3 music.sqlite < data_loading.sql
