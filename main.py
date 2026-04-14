import sys
from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QMessageBox,
    QTableWidgetItem,
    QInputDialog,
)
from PySide6.QtCore import QTime, QTimer, QObject, QEvent

from ui_main import Ui_MainWindow
from reservation_dll import DoublyLinkedList


class SelectAllOnFocus(QObject):
    def eventFilter(self, obj, event):
        if event.type() == QEvent.FocusIn:
            QTimer.singleShot(0, lambda: obj.lineEdit().selectAll())
        elif event.type() == QEvent.MouseButtonPress:
            QTimer.singleShot(0, lambda: obj.lineEdit().selectAll())
        return super().eventFilter(obj, event)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.dll = DoublyLinkedList()

        self.ambil_widget()
        self.konfigurasi_awal()
        self.hubungkan_tombol()
        self.pasang_event_filter()

    def get_widget(self, *names):
        for name in names:
            if hasattr(self.ui, name):
                return getattr(self.ui, name)
        raise AttributeError(f"Widget tidak ditemukan: {names}")

    def ambil_widget(self):
        self.inp_nama = self.get_widget("inpnama", "inp_nama")
        self.inp_jumlah = self.get_widget("inpjumlah", "inp_jumlah")
        self.inp_meja = self.get_widget("inpmeja", "inp_meja")
        self.inp_jam = self.get_widget("inpjam", "inp_jam")
        self.inp_search = self.get_widget("inpsearch", "inp_search")
        self.table = self.get_widget("table")

        self.btn_insert = self.get_widget("btnInsert", "btn_insert")
        self.btn_delete = self.get_widget("btnDelete", "btn_delete")
        self.btn_search = self.get_widget("btnSearch", "btn_search")
        self.btn_sort = self.get_widget("btnsort", "btn_sort")
        self.btn_display = self.get_widget("btndisplay", "btn_display")

        self.stat_reservasi = self.get_widget("statVal", "stat_val")
        self.stat_tamu = self.get_widget("statVal2", "statVal_2", "stat_val_2")
        self.stat_meja = self.get_widget("statVal3", "statVal_3", "stat_val_3")

    def konfigurasi_awal(self):
        self.inp_nama.clear()
        self.inp_search.clear()

        self.inp_nama.setPlaceholderText("Masukkan nama")
        self.inp_search.setPlaceholderText("Cari nama atau meja")

        self.inp_jumlah.setMinimum(0)
        self.inp_jumlah.setMaximum(20)
        self.inp_jumlah.setValue(0)

        self.inp_meja.setMinimum(0)
        self.inp_meja.setMaximum(30)
        self.inp_meja.setValue(0)

        self.inp_jam.setDisplayFormat("HH:mm")
        self.inp_jam.setMinimumTime(QTime(0, 0))
        self.inp_jam.setMaximumTime(QTime(23, 59))
        self.inp_jam.setTime(QTime(0, 0))
        self.inp_jam.setWrapping(True)
        self.inp_jam.setKeyboardTracking(False)

        self.table.setRowCount(0)

        self.stat_reservasi.setText("0")
        self.stat_tamu.setText("0")
        self.stat_meja.setText("-")

    def hubungkan_tombol(self):
        self.btn_insert.clicked.connect(self.insert_data)
        self.btn_delete.clicked.connect(self.delete_data)
        self.btn_search.clicked.connect(self.search_data)
        self.btn_sort.clicked.connect(self.sort_data)
        self.btn_display.clicked.connect(self.display_data)

    def pasang_event_filter(self):
        self.selector_jumlah = SelectAllOnFocus()
        self.selector_meja = SelectAllOnFocus()
        self.selector_jam = SelectAllOnFocus()

        self.inp_jumlah.installEventFilter(self.selector_jumlah)
        self.inp_meja.installEventFilter(self.selector_meja)
        self.inp_jam.installEventFilter(self.selector_jam)

    def insert_data(self):
        nama = self.inp_nama.text().strip()
        orang = self.inp_jumlah.value()
        meja = self.inp_meja.value()
        jam = self.inp_jam.time().toString("HH:mm")

        if not nama:
            QMessageBox.warning(self, "Peringatan", "Nama pemesan tidak boleh kosong")
            return

        if orang <= 0:
            QMessageBox.warning(self, "Peringatan", "Jumlah orang harus lebih dari 0")
            return

        if meja <= 0:
            QMessageBox.warning(self, "Peringatan", "Nomor meja harus lebih dari 0")
            return

        if self.dll.cek_bentrok_meja(meja, jam):
            QMessageBox.warning(
                self,
                "Peringatan",
                f"Meja M-{meja} sudah dipakai pada jam {jam}",
            )
            return

        self.dll.insert(nama, orang, meja, jam)
        self.dll.sort("jam")
        self.display_data()
        self.reset_input()

    def delete_data(self):
        keyword = self.inp_search.text().strip()

        if not keyword:
            QMessageBox.warning(
                self,
                "Peringatan",
                "Masukkan nama atau meja yang ingin dihapus",
            )
            return

        if self.dll.delete(keyword):
            QMessageBox.information(self, "Sukses", "Data berhasil dihapus")
        else:
            QMessageBox.information(self, "Info", "Data tidak ditemukan")

        self.display_data()

    def search_data(self):
        keyword = self.inp_search.text().strip()

        if not keyword:
            QMessageBox.warning(self, "Peringatan", "Masukkan kata kunci pencarian")
            return

        hasil = self.dll.search(keyword)
        self.tampilkan_ke_tabel(hasil)

        if not hasil:
            QMessageBox.information(self, "Info", "Data tidak ditemukan")

    def sort_data(self):
        pilihan, ok = QInputDialog.getItem(
            self,
            "Pilih Sorting",
            "Urutkan data berdasarkan:",
            ["Jam Reservasi", "Nama Pemesan (A-Z)", "Nomor Meja (Kecil-Besar)"],
            0,
            False,
        )

        if not ok:
            return

        if pilihan == "Jam Reservasi":
            self.dll.sort("jam")
        elif pilihan == "Nama Pemesan (A-Z)":
            self.dll.sort("nama")
        elif pilihan == "Nomor Meja (Kecil-Besar)":
            self.dll.sort("meja")

        self.display_data()

    def display_data(self):
        data = self.dll.display()
        self.tampilkan_ke_tabel(data)
        self.update_statistik()

    def tampilkan_ke_tabel(self, data):
        self.table.setRowCount(0)

        for row, item in enumerate(data):
            self.table.insertRow(row)
            self.table.setItem(row, 0, QTableWidgetItem(str(row + 1)))
            self.table.setItem(row, 1, QTableWidgetItem(item.nama))
            self.table.setItem(row, 2, QTableWidgetItem(f"{item.orang} org"))
            self.table.setItem(row, 3, QTableWidgetItem(item.jam))
            self.table.setItem(row, 4, QTableWidgetItem(f"M-{item.meja}"))
            self.table.setItem(row, 5, QTableWidgetItem("Confirmed"))

    def reset_input(self):
        self.inp_nama.clear()
        self.inp_jumlah.setValue(0)
        self.inp_meja.setValue(0)
        self.inp_jam.setTime(QTime(0, 0))

    def update_statistik(self):
        self.stat_reservasi.setText(str(self.dll.count_reservasi()))
        self.stat_tamu.setText(str(self.dll.count_total_tamu()))
        self.stat_meja.setText(self.dll.meja_pertama())


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())