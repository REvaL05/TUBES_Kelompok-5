# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main.ui'
##
## Created by: Qt User Interface Compiler version 6.11.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QFrame, QHBoxLayout,
    QHeaderView, QLabel, QLineEdit, QMainWindow,
    QPushButton, QSizePolicy, QSpacerItem, QSpinBox,
    QTableWidget, QTableWidgetItem, QTimeEdit, QVBoxLayout,
    QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1100, 700)
        MainWindow.setMinimumSize(QSize(1100, 700))
        MainWindow.setStyleSheet(u"QMainWindow, QWidget#central { background-color: #0c0906; }\n"
"QLabel { color: #d4c4b2; background: transparent; }\n"
"QLabel#title { font-family: 'Georgia', 'Times New Roman', serif; font-size: 24px; font-weight: bold; color: #f5eadd; }\n"
"QFrame#statChip, QFrame#statChip_2, QFrame#statChip_3 { background-color: transparent; border: 1px solid #3d3020; border-radius: 12px; }\n"
"QLabel#statVal, QLabel#statVal_2, QLabel#statVal_3 { font-size: 20px; font-weight: bold; color: #e0bf8b; }\n"
"QLabel#statLbl, QLabel#statLbl_2, QLabel#statLbl_3 { font-size: 10px; color: #7a6345; letter-spacing: 1px; }\n"
"QFrame#panel, QFrame#panel_2 { background-color: #120e0a; border: 1px solid #2e2417; border-radius: 12px; }\n"
"QLabel#panelTitle, QLabel#panelTitle_2 { font-size: 14px; font-weight: bold; color: #e0bf8b; }\n"
"QLabel#formLabel, QLabel#formLabel_2, QLabel#formLabel_3, QLabel#formLabel_4, QLabel#formLabel_5 { font-size: 10px; color: #7a6345; letter-spacing: 1px; }\n"
"QLineEdit, QTimeEdit, QSpinBox { background-col"
                        "or: #17120d; border: 1px solid #3d3020; border-radius: 8px; padding: 4px 12px; color: #d4c4b2; font-size: 13px; }\n"
"QLineEdit:focus, QTimeEdit:focus, QSpinBox:focus { border: 1px solid #c49c5e; background-color: #1f1811; }\n"
"QLineEdit::placeholder { color: #5c4a33; }\n"
"QSpinBox::up-button, QSpinBox::down-button, QTimeEdit::up-button, QTimeEdit::down-button { background-color: rgba(224, 191, 139, 0.1); border: none; width: 16px; }\n"
"\n"
"QPushButton#btnInsert { background-color: transparent; border: 1px solid #e0bf8b; border-radius: 8px; color: #e0bf8b; font-size: 13px; font-weight: bold; padding: 8px 18px; }\n"
"QPushButton#btnInsert:hover { background-color: rgba(224, 191, 139, 0.15); }\n"
"QPushButton#btnInsert:pressed { background-color: rgba(224, 191, 139, 0.3); }\n"
"\n"
"QPushButton#btnDelete { background-color: transparent; border: 1px solid #5c2e2e; border-radius: 8px; color: #b36b6b; font-size: 13px; padding: 8px 18px; }\n"
"QPushButton#btnDelete:hover { background-color: rgba(92, 46, 46, 0.2)"
                        "; }\n"
"QPushButton#btnSearch { background-color: transparent; border: 1px solid #303d52; border-radius: 8px; color: #7293c4; font-size: 13px; padding: 7px 16px; }\n"
"QPushButton#btnSearch:hover { background-color: rgba(48, 61, 82, 0.3); }\n"
"QPushButton#btn_sort, QPushButton#btn_display { background-color: transparent; border: 1px solid #3d3020; border-radius: 8px; color: #a38965; font-size: 13px; padding: 7px 16px; }\n"
"QPushButton#btn_sort:hover, QPushButton#btn_display:hover { border-color: #e0bf8b; color: #e0bf8b; }\n"
"\n"
"QTableWidget { background-color: transparent; border: none; color: #d4c4b2; font-size: 13px; outline: none; }\n"
"QTableWidget::item { padding: 10px 12px 10px 2px; border-bottom: 1px solid #1f1811; }\n"
"QTableWidget::item:selected { background-color: rgba(224, 191, 139, 0.1); color: #f5eadd; }\n"
"QHeaderView::section { background-color: transparent; color: #7a6345; font-size: 10px; letter-spacing: 1px; padding: 10px 12px 10px 2px; border: none; border-bottom: 1px solid #2e2417; t"
                        "ext-align: left; }\n"
"   style sheet saya kayak gini")
        self.central = QWidget(MainWindow)
        self.central.setObjectName(u"central")
        self.verticalLayout = QVBoxLayout(self.central)
        self.verticalLayout.setSpacing(24)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(32, 32, 32, 32)
        self.headerFrame = QFrame(self.central)
        self.headerFrame.setObjectName(u"headerFrame")
        self.headerFrame.setStyleSheet(u"background: transparent; border-bottom: 1px solid #2e2417; padding-bottom: 8px;")
        self.horizontalLayout = QHBoxLayout(self.headerFrame)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 0, 0, 16)
        self.icon = QLabel(self.headerFrame)
        self.icon.setObjectName(u"icon")
        self.icon.setMinimumSize(QSize(46, 46))
        self.icon.setMaximumSize(QSize(46, 46))
        font = QFont()
        font.setFamilies([u"Segoe UI Emoji"])
        font.setPointSize(18)
        self.icon.setFont(font)
        self.icon.setStyleSheet(u"border: 1px solid #4a3b26; border-radius: 23px; color: #b39b7d;")
        self.icon.setAlignment(Qt.AlignCenter)

        self.horizontalLayout.addWidget(self.icon)

        self.titleLayout = QHBoxLayout()
        self.titleLayout.setObjectName(u"titleLayout")
        self.titleLayout.setContentsMargins(12, -1, -1, -1)
        self.title = QLabel(self.headerFrame)
        self.title.setObjectName(u"title")

        self.titleLayout.addWidget(self.title)


        self.horizontalLayout.addLayout(self.titleLayout)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer)

        self.statChip = QFrame(self.headerFrame)
        self.statChip.setObjectName(u"statChip")
        self.statChip.setMinimumSize(QSize(100, 0))
        self.verticalLayout_2 = QVBoxLayout(self.statChip)
        self.verticalLayout_2.setSpacing(2)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(16, 12, 16, 12)
        self.statVal = QLabel(self.statChip)
        self.statVal.setObjectName(u"statVal")
        self.statVal.setAlignment(Qt.AlignCenter)

        self.verticalLayout_2.addWidget(self.statVal)

        self.statLbl = QLabel(self.statChip)
        self.statLbl.setObjectName(u"statLbl")
        self.statLbl.setAlignment(Qt.AlignCenter)

        self.verticalLayout_2.addWidget(self.statLbl)


        self.horizontalLayout.addWidget(self.statChip)

        self.statChip_2 = QFrame(self.headerFrame)
        self.statChip_2.setObjectName(u"statChip_2")
        self.statChip_2.setMinimumSize(QSize(100, 0))
        self.verticalLayout_3 = QVBoxLayout(self.statChip_2)
        self.verticalLayout_3.setSpacing(2)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.verticalLayout_3.setContentsMargins(16, 12, 16, 12)
        self.statVal_2 = QLabel(self.statChip_2)
        self.statVal_2.setObjectName(u"statVal_2")
        self.statVal_2.setAlignment(Qt.AlignCenter)

        self.verticalLayout_3.addWidget(self.statVal_2)

        self.statLbl_2 = QLabel(self.statChip_2)
        self.statLbl_2.setObjectName(u"statLbl_2")
        self.statLbl_2.setAlignment(Qt.AlignCenter)

        self.verticalLayout_3.addWidget(self.statLbl_2)


        self.horizontalLayout.addWidget(self.statChip_2)

        self.statChip_3 = QFrame(self.headerFrame)
        self.statChip_3.setObjectName(u"statChip_3")
        self.statChip_3.setMinimumSize(QSize(120, 0))
        self.verticalLayout_4 = QVBoxLayout(self.statChip_3)
        self.verticalLayout_4.setSpacing(2)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.verticalLayout_4.setContentsMargins(16, 12, 16, 12)
        self.statVal_3 = QLabel(self.statChip_3)
        self.statVal_3.setObjectName(u"statVal_3")
        self.statVal_3.setAlignment(Qt.AlignCenter)

        self.verticalLayout_4.addWidget(self.statVal_3)

        self.statLbl_3 = QLabel(self.statChip_3)
        self.statLbl_3.setObjectName(u"statLbl_3")
        self.statLbl_3.setAlignment(Qt.AlignCenter)

        self.verticalLayout_4.addWidget(self.statLbl_3)


        self.horizontalLayout.addWidget(self.statChip_3)


        self.verticalLayout.addWidget(self.headerFrame)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setSpacing(24)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.panel = QFrame(self.central)
        self.panel.setObjectName(u"panel")
        self.panel.setMinimumSize(QSize(320, 0))
        self.panel.setMaximumSize(QSize(320, 16777215))
        self.verticalLayout_5 = QVBoxLayout(self.panel)
        self.verticalLayout_5.setSpacing(0)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.verticalLayout_5.setContentsMargins(0, 0, 0, 0)
        self.formHeader = QWidget(self.panel)
        self.formHeader.setObjectName(u"formHeader")
        self.formHeader.setStyleSheet(u"background:transparent; border-bottom:1px solid #2e2417;")
        self.horizontalLayout_3 = QHBoxLayout(self.formHeader)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.horizontalLayout_3.setContentsMargins(22, 18, 22, 14)
        self.panelTitle = QLabel(self.formHeader)
        self.panelTitle.setObjectName(u"panelTitle")

        self.horizontalLayout_3.addWidget(self.panelTitle)


        self.verticalLayout_5.addWidget(self.formHeader)

        self.formBody = QWidget(self.panel)
        self.formBody.setObjectName(u"formBody")
        self.formBody.setStyleSheet(u"background:transparent;")
        self.verticalLayout_6 = QVBoxLayout(self.formBody)
        self.verticalLayout_6.setSpacing(22)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.verticalLayout_6.setContentsMargins(22, 20, 22, 22)
        self.vbox_nama = QVBoxLayout()
        self.vbox_nama.setSpacing(6)
        self.vbox_nama.setObjectName(u"vbox_nama")
        self.formLabel = QLabel(self.formBody)
        self.formLabel.setObjectName(u"formLabel")

        self.vbox_nama.addWidget(self.formLabel)

        self.inp_nama = QLineEdit(self.formBody)
        self.inp_nama.setObjectName(u"inp_nama")
        self.inp_nama.setMinimumSize(QSize(0, 34))

        self.vbox_nama.addWidget(self.inp_nama)


        self.verticalLayout_6.addLayout(self.vbox_nama)

        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setSpacing(12)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.verticalLayout_7 = QVBoxLayout()
        self.verticalLayout_7.setSpacing(6)
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.formLabel_2 = QLabel(self.formBody)
        self.formLabel_2.setObjectName(u"formLabel_2")

        self.verticalLayout_7.addWidget(self.formLabel_2)

        self.inp_jumlah = QSpinBox(self.formBody)
        self.inp_jumlah.setObjectName(u"inp_jumlah")
        self.inp_jumlah.setMinimumSize(QSize(0, 34))
        self.inp_jumlah.setMinimum(1)
        self.inp_jumlah.setMaximum(20)
        self.inp_jumlah.setValue(4)

        self.verticalLayout_7.addWidget(self.inp_jumlah)


        self.horizontalLayout_4.addLayout(self.verticalLayout_7)

        self.verticalLayout_8 = QVBoxLayout()
        self.verticalLayout_8.setSpacing(6)
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.formLabel_3 = QLabel(self.formBody)
        self.formLabel_3.setObjectName(u"formLabel_3")

        self.verticalLayout_8.addWidget(self.formLabel_3)

        self.inp_meja = QSpinBox(self.formBody)
        self.inp_meja.setObjectName(u"inp_meja")
        self.inp_meja.setMinimumSize(QSize(0, 34))
        self.inp_meja.setMinimum(1)
        self.inp_meja.setMaximum(30)
        self.inp_meja.setValue(7)

        self.verticalLayout_8.addWidget(self.inp_meja)


        self.horizontalLayout_4.addLayout(self.verticalLayout_8)


        self.verticalLayout_6.addLayout(self.horizontalLayout_4)

        self.vbox_jam = QVBoxLayout()
        self.vbox_jam.setSpacing(6)
        self.vbox_jam.setObjectName(u"vbox_jam")
        self.formLabel_4 = QLabel(self.formBody)
        self.formLabel_4.setObjectName(u"formLabel_4")

        self.vbox_jam.addWidget(self.formLabel_4)

        self.inp_jam = QTimeEdit(self.formBody)
        self.inp_jam.setObjectName(u"inp_jam")
        self.inp_jam.setMinimumSize(QSize(0, 34))
        self.inp_jam.setTime(QTime(12, 0, 0))

        self.vbox_jam.addWidget(self.inp_jam)


        self.verticalLayout_6.addLayout(self.vbox_jam)

        self.ornament = QLabel(self.formBody)
        self.ornament.setObjectName(u"ornament")
        self.ornament.setStyleSheet(u"color: #3d3020; font-size: 11px; margin: 4px 0;")
        self.ornament.setAlignment(Qt.AlignCenter)

        self.verticalLayout_6.addWidget(self.ornament)

        self.horizontalLayout_5 = QHBoxLayout()
        self.horizontalLayout_5.setSpacing(12)
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.btnInsert = QPushButton(self.formBody)
        self.btnInsert.setObjectName(u"btnInsert")
        self.btnInsert.setMinimumSize(QSize(0, 38))

        self.horizontalLayout_5.addWidget(self.btnInsert)

        self.btnDelete = QPushButton(self.formBody)
        self.btnDelete.setObjectName(u"btnDelete")
        self.btnDelete.setMinimumSize(QSize(0, 38))

        self.horizontalLayout_5.addWidget(self.btnDelete)


        self.verticalLayout_6.addLayout(self.horizontalLayout_5)

        self.sep = QFrame(self.formBody)
        self.sep.setObjectName(u"sep")
        self.sep.setStyleSheet(u"border-top: 1px solid #2e2417; margin: 8px 0;")
        self.sep.setFrameShape(QFrame.HLine)

        self.verticalLayout_6.addWidget(self.sep)

        self.vbox_cari = QVBoxLayout()
        self.vbox_cari.setSpacing(6)
        self.vbox_cari.setObjectName(u"vbox_cari")
        self.formLabel_5 = QLabel(self.formBody)
        self.formLabel_5.setObjectName(u"formLabel_5")

        self.vbox_cari.addWidget(self.formLabel_5)

        self.horizontalLayout_6 = QHBoxLayout()
        self.horizontalLayout_6.setSpacing(10)
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.inp_search = QLineEdit(self.formBody)
        self.inp_search.setObjectName(u"inp_search")
        self.inp_search.setMinimumSize(QSize(0, 34))

        self.horizontalLayout_6.addWidget(self.inp_search)

        self.btnSearch = QPushButton(self.formBody)
        self.btnSearch.setObjectName(u"btnSearch")
        self.btnSearch.setMinimumSize(QSize(0, 34))

        self.horizontalLayout_6.addWidget(self.btnSearch)


        self.vbox_cari.addLayout(self.horizontalLayout_6)


        self.verticalLayout_6.addLayout(self.vbox_cari)

        self.horizontalLayout_7 = QHBoxLayout()
        self.horizontalLayout_7.setSpacing(10)
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.btn_sort = QPushButton(self.formBody)
        self.btn_sort.setObjectName(u"btn_sort")
        self.btn_sort.setMinimumSize(QSize(0, 34))

        self.horizontalLayout_7.addWidget(self.btn_sort)

        self.btn_display = QPushButton(self.formBody)
        self.btn_display.setObjectName(u"btn_display")
        self.btn_display.setMinimumSize(QSize(0, 34))

        self.horizontalLayout_7.addWidget(self.btn_display)


        self.verticalLayout_6.addLayout(self.horizontalLayout_7)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_6.addItem(self.verticalSpacer)


        self.verticalLayout_5.addWidget(self.formBody)


        self.horizontalLayout_2.addWidget(self.panel)

        self.panel_2 = QFrame(self.central)
        self.panel_2.setObjectName(u"panel_2")
        self.verticalLayout_9 = QVBoxLayout(self.panel_2)
        self.verticalLayout_9.setSpacing(0)
        self.verticalLayout_9.setObjectName(u"verticalLayout_9")
        self.verticalLayout_9.setContentsMargins(0, 0, 0, 0)
        self.tableHeader = QWidget(self.panel_2)
        self.tableHeader.setObjectName(u"tableHeader")
        self.tableHeader.setStyleSheet(u"background:transparent; border-bottom:1px solid #2e2417;")
        self.horizontalLayout_8 = QHBoxLayout(self.tableHeader)
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.horizontalLayout_8.setContentsMargins(22, 18, 22, 14)
        self.panelTitle_2 = QLabel(self.tableHeader)
        self.panelTitle_2.setObjectName(u"panelTitle_2")

        self.horizontalLayout_8.addWidget(self.panelTitle_2)

        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_8.addItem(self.horizontalSpacer_2)

        self.tbl_note = QLabel(self.tableHeader)
        self.tbl_note.setObjectName(u"tbl_note")
        self.tbl_note.setStyleSheet(u"color: #7a6345; font-size: 11px; font-style: italic;")

        self.horizontalLayout_8.addWidget(self.tbl_note)


        self.verticalLayout_9.addWidget(self.tableHeader)

        self.table = QTableWidget(self.panel_2)
        if (self.table.columnCount() < 6):
            self.table.setColumnCount(6)
        __qtablewidgetitem = QTableWidgetItem()
        __qtablewidgetitem.setTextAlignment(Qt.AlignLeading|Qt.AlignVCenter)
        self.table.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        __qtablewidgetitem1.setTextAlignment(Qt.AlignLeading|Qt.AlignVCenter)
        self.table.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        __qtablewidgetitem2.setTextAlignment(Qt.AlignLeading|Qt.AlignVCenter)
        self.table.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        __qtablewidgetitem3.setTextAlignment(Qt.AlignLeading|Qt.AlignVCenter)
        self.table.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        __qtablewidgetitem4.setTextAlignment(Qt.AlignLeading|Qt.AlignVCenter)
        self.table.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        __qtablewidgetitem5 = QTableWidgetItem()
        __qtablewidgetitem5.setTextAlignment(Qt.AlignLeading|Qt.AlignVCenter)
        self.table.setHorizontalHeaderItem(5, __qtablewidgetitem5)
        if (self.table.rowCount() < 3):
            self.table.setRowCount(3)
        __qtablewidgetitem6 = QTableWidgetItem()
        self.table.setItem(0, 0, __qtablewidgetitem6)
        __qtablewidgetitem7 = QTableWidgetItem()
        self.table.setItem(0, 1, __qtablewidgetitem7)
        __qtablewidgetitem8 = QTableWidgetItem()
        self.table.setItem(0, 2, __qtablewidgetitem8)
        __qtablewidgetitem9 = QTableWidgetItem()
        self.table.setItem(0, 3, __qtablewidgetitem9)
        __qtablewidgetitem10 = QTableWidgetItem()
        self.table.setItem(0, 4, __qtablewidgetitem10)
        __qtablewidgetitem11 = QTableWidgetItem()
        self.table.setItem(0, 5, __qtablewidgetitem11)
        __qtablewidgetitem12 = QTableWidgetItem()
        self.table.setItem(1, 0, __qtablewidgetitem12)
        __qtablewidgetitem13 = QTableWidgetItem()
        self.table.setItem(1, 1, __qtablewidgetitem13)
        __qtablewidgetitem14 = QTableWidgetItem()
        self.table.setItem(1, 2, __qtablewidgetitem14)
        __qtablewidgetitem15 = QTableWidgetItem()
        self.table.setItem(1, 3, __qtablewidgetitem15)
        __qtablewidgetitem16 = QTableWidgetItem()
        self.table.setItem(1, 4, __qtablewidgetitem16)
        __qtablewidgetitem17 = QTableWidgetItem()
        self.table.setItem(1, 5, __qtablewidgetitem17)
        __qtablewidgetitem18 = QTableWidgetItem()
        self.table.setItem(2, 0, __qtablewidgetitem18)
        __qtablewidgetitem19 = QTableWidgetItem()
        self.table.setItem(2, 1, __qtablewidgetitem19)
        __qtablewidgetitem20 = QTableWidgetItem()
        self.table.setItem(2, 2, __qtablewidgetitem20)
        __qtablewidgetitem21 = QTableWidgetItem()
        self.table.setItem(2, 3, __qtablewidgetitem21)
        __qtablewidgetitem22 = QTableWidgetItem()
        self.table.setItem(2, 4, __qtablewidgetitem22)
        __qtablewidgetitem23 = QTableWidgetItem()
        self.table.setItem(2, 5, __qtablewidgetitem23)
        self.table.setObjectName(u"table")
        self.table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.table.setShowGrid(False)
        self.table.horizontalHeader().setDefaultSectionSize(140)
        self.table.horizontalHeader().setStretchLastSection(True)
        self.table.verticalHeader().setVisible(False)

        self.verticalLayout_9.addWidget(self.table)


        self.horizontalLayout_2.addWidget(self.panel_2)

        self.horizontalLayout_2.setStretch(1, 1)

        self.verticalLayout.addLayout(self.horizontalLayout_2)

        MainWindow.setCentralWidget(self.central)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"Restorant Da Vinci", None))
        self.icon.setText(QCoreApplication.translate("MainWindow", u"\U0001f37d", None))
        self.title.setText(QCoreApplication.translate("MainWindow", u"Restorant Da Vinci", None))
        self.statVal.setText(QCoreApplication.translate("MainWindow", u"3", None))
        self.statLbl.setText(QCoreApplication.translate("MainWindow", u"RESERVASI", None))
        self.statVal_2.setText(QCoreApplication.translate("MainWindow", u"12", None))
        self.statLbl_2.setText(QCoreApplication.translate("MainWindow", u"TOTAL TAMU", None))
        self.statVal_3.setText(QCoreApplication.translate("MainWindow", u"M-1", None))
        self.statLbl_3.setText(QCoreApplication.translate("MainWindow", u"MEJA PERTAMA", None))
        self.panelTitle.setText(QCoreApplication.translate("MainWindow", u"Input Reservasi", None))
        self.formLabel.setText(QCoreApplication.translate("MainWindow", u"NAMA PEMESAN", None))
        self.inp_nama.setPlaceholderText(QCoreApplication.translate("MainWindow", u"cth: Budi Santoso", None))
        self.formLabel_2.setText(QCoreApplication.translate("MainWindow", u"JUMLAH ORANG", None))
        self.formLabel_3.setText(QCoreApplication.translate("MainWindow", u"NOMOR MEJA", None))
        self.formLabel_4.setText(QCoreApplication.translate("MainWindow", u"JAM RESERVASI", None))
        self.inp_jam.setDisplayFormat(QCoreApplication.translate("MainWindow", u"HH:mm", None))
        self.ornament.setText(QCoreApplication.translate("MainWindow", u"\u2726  \u2726  \u2726", None))
        self.btnInsert.setText(QCoreApplication.translate("MainWindow", u"+ Insert", None))
        self.btnDelete.setText(QCoreApplication.translate("MainWindow", u"Delete", None))
        self.formLabel_5.setText(QCoreApplication.translate("MainWindow", u"PENCARIAN", None))
        self.inp_search.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Nama atau meja...", None))
        self.btnSearch.setText(QCoreApplication.translate("MainWindow", u"Search", None))
        self.btn_sort.setText(QCoreApplication.translate("MainWindow", u"Sort Jam \u2191", None))
        self.btn_display.setText(QCoreApplication.translate("MainWindow", u"Display All", None))
        self.panelTitle_2.setText(QCoreApplication.translate("MainWindow", u"Data Reservasi", None))
        self.tbl_note.setText(QCoreApplication.translate("MainWindow", u"urutan jam reservasi", None))
        ___qtablewidgetitem = self.table.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("MainWindow", u"    No.", None))
        ___qtablewidgetitem1 = self.table.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("MainWindow", u"NAMA PEMESAN", None))
        ___qtablewidgetitem2 = self.table.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("MainWindow", u"ORANG", None))
        ___qtablewidgetitem3 = self.table.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("MainWindow", u"JAM", None))
        ___qtablewidgetitem4 = self.table.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("MainWindow", u"MEJA", None))
        ___qtablewidgetitem5 = self.table.horizontalHeaderItem(5)
        ___qtablewidgetitem5.setText(QCoreApplication.translate("MainWindow", u"STATUS", None))

        __sortingEnabled = self.table.isSortingEnabled()
        self.table.setSortingEnabled(False)
        ___qtablewidgetitem6 = self.table.item(0, 0)
        ___qtablewidgetitem6.setText(QCoreApplication.translate("MainWindow", u"    1", None))
        ___qtablewidgetitem7 = self.table.item(0, 1)
        ___qtablewidgetitem7.setText(QCoreApplication.translate("MainWindow", u"Ahmad Fauzi", None))
        ___qtablewidgetitem8 = self.table.item(0, 2)
        ___qtablewidgetitem8.setText(QCoreApplication.translate("MainWindow", u"6 org", None))
        ___qtablewidgetitem9 = self.table.item(0, 3)
        ___qtablewidgetitem9.setText(QCoreApplication.translate("MainWindow", u"11:00", None))
        ___qtablewidgetitem10 = self.table.item(0, 4)
        ___qtablewidgetitem10.setText(QCoreApplication.translate("MainWindow", u"M-1", None))
        ___qtablewidgetitem11 = self.table.item(0, 5)
        ___qtablewidgetitem11.setText(QCoreApplication.translate("MainWindow", u"Confirmed", None))
        ___qtablewidgetitem12 = self.table.item(1, 0)
        ___qtablewidgetitem12.setText(QCoreApplication.translate("MainWindow", u"    2", None))
        ___qtablewidgetitem13 = self.table.item(1, 1)
        ___qtablewidgetitem13.setText(QCoreApplication.translate("MainWindow", u"Budi Santoso", None))
        ___qtablewidgetitem14 = self.table.item(1, 2)
        ___qtablewidgetitem14.setText(QCoreApplication.translate("MainWindow", u"4 org", None))
        ___qtablewidgetitem15 = self.table.item(1, 3)
        ___qtablewidgetitem15.setText(QCoreApplication.translate("MainWindow", u"12:00", None))
        ___qtablewidgetitem16 = self.table.item(1, 4)
        ___qtablewidgetitem16.setText(QCoreApplication.translate("MainWindow", u"M-3", None))
        ___qtablewidgetitem17 = self.table.item(1, 5)
        ___qtablewidgetitem17.setText(QCoreApplication.translate("MainWindow", u"Pending", None))
        ___qtablewidgetitem18 = self.table.item(2, 0)
        ___qtablewidgetitem18.setText(QCoreApplication.translate("MainWindow", u"    3", None))
        ___qtablewidgetitem19 = self.table.item(2, 1)
        ___qtablewidgetitem19.setText(QCoreApplication.translate("MainWindow", u"Siti Rahayu", None))
        ___qtablewidgetitem20 = self.table.item(2, 2)
        ___qtablewidgetitem20.setText(QCoreApplication.translate("MainWindow", u"2 org", None))
        ___qtablewidgetitem21 = self.table.item(2, 3)
        ___qtablewidgetitem21.setText(QCoreApplication.translate("MainWindow", u"13:30", None))
        ___qtablewidgetitem22 = self.table.item(2, 4)
        ___qtablewidgetitem22.setText(QCoreApplication.translate("MainWindow", u"M-7", None))
        ___qtablewidgetitem23 = self.table.item(2, 5)
        ___qtablewidgetitem23.setText(QCoreApplication.translate("MainWindow", u"VIP", None))
        self.table.setSortingEnabled(__sortingEnabled)

    # retranslateUi

