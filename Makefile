ui:
	pyside6-uic main_window.ui -o ui_mainwindow.py

run: ui
	QT_SCALE_FACTOR=2 python main.py
