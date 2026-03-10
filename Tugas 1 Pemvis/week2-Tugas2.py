# Nama : Datu Reksa Hamza Putra
# NIM : F1D02310045

import sys #sys Digunakan untuk mengakses argumen sistem dan untuk sys.exit() saat aplikasi ditutup.   
from PySide6.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout, QHBoxLayout, QMessageBox
)

class KonversiSuhu(QWidget): #class ini adalah GUI window utama untuk menampilkan aplikasi
    def __init__(self):
        super().__init__() #super().__init__() memanggil constructor dari QWidget.
        self.setWindowTitle("Konversi Suhu")
        self.resize(300, 200)
        self.setup_ui() #Memanggil fungsi untuk membuat seluruh komponen GUI.

    def setup_ui(self):
        layout = QVBoxLayout()

        # kode di bawah ini untuk Input suhu Celsius dimana QLineEdit() berguna agar input pengguna terbaca
        self.celsius_input = QLineEdit()
        self.celsius_input.setPlaceholderText("Masukkan suhu dalam Celsius")
        layout.addWidget(QLabel("Suhu (Celsius):"))
        layout.addWidget(self.celsius_input)

        # kode di bawah ini berguna untuk membuat tombol tombol konversi
        tombol_layout = QHBoxLayout() #QHboxLayout() digunakan agar box bisa berderet secara horizontal
        self.f_btn = QPushButton("Ke Fahrenheit") #QPushButton digunakan agar tombol bisa ditekan dan melakukan eksekusi dari kode selanjutnya
        self.k_btn = QPushButton("Ke Kelvin")
        self.r_btn = QPushButton("Ke Reamur")
        tombol_layout.addWidget(self.f_btn)
        tombol_layout.addWidget(self.k_btn)
        tombol_layout.addWidget(self.r_btn)
        layout.addLayout(tombol_layout)

        # Label hasil
        self.hasil_label = QLabel("")
        layout.addWidget(QLabel("Hasil:"))
        layout.addWidget(self.hasil_label)

        self.setLayout(layout)

        # Menghubungkan setiap tombol konversi ke eksekusi kode berikutnya
        self.f_btn.clicked.connect(self.ke_fahrenheit)
        self.k_btn.clicked.connect(self.ke_kelvin)
        self.r_btn.clicked.connect(self.ke_reamur)

    #kode di bawah ini berguna untuk mengambil data input yang sudah dimasukkan pengguna pada kode sebelumnya dan mencegah huruf di input
    def ambil_input(self):
        try:
            c = float(self.celsius_input.text().strip())
            return c
        except ValueError:
            QMessageBox.warning(self, "Error", "Input harus berupa angka!")
            return None

    #kode di bawah ini untuk mengkonversi dari celcius ke fahrenheit dengan mengambil nilai celcius dan dengan rumus fahrenheit
    def ke_fahrenheit(self):
        c = self.ambil_input()
        if c is not None:
            f = (c * 9/5) + 32 #ni rumusnya
            self.hasil_label.setText(f"{f:.2f} °F")

    #kode di bawah ini untuk mengkonversi dari celcius ke kelvin dengan cara kerja yg sama seperti fahrenheit
    def ke_kelvin(self):
        c = self.ambil_input()
        if c is not None:
            k = c + 273.15 #ini rumus untuk kelvin
            self.hasil_label.setText(f"{k:.2f} K")

    #kode di bawah ini untuk mengonversi dari celcius ke reamur cara kerjanya sama seperti 2 kode di atas
    def ke_reamur(self):
        c = self.ambil_input()
        if c is not None:
            r = c * 4/5 #ini rumusnya
            self.hasil_label.setText(f"{r:.2f} °Re")

if __name__ == "__main__": 
    app = QApplication(sys.argv) # untuk membuat sebuah program aplikasi
    window = KonversiSuhu() # yang mana didalamnya terdapat window untuk tampilan secara keseluruhan 
    window.show() # kemudian ditampilkan dengan .show()
    sys.exit(app.exec()) #dan dapat dijalankan sampai user menutupnya