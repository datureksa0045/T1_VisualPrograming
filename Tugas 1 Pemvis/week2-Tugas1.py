# Nama : Datu Reksa Hamza Putra
# NIM : F1D02310045

#Bagian di bawah ini digunakan untuk mengimpor modul yang diperlukan agar program dapat berjalan dan membuat antarmuka grafis.
import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout, QHBoxLayout, QComboBox, QMessageBox
)

class BiodataForm(QWidget): #mendefinisikan class utama aplikasi bernama BiodataForm.
    def __init__(self): #kode ini merupakan constructor class yang akan dijalankan saat objek BiodataForm dibuat.
        super().__init__()
        self.setWindowTitle("Form Biodata")
        self.resize(400, 300)
        self.setup_ui() #memanggil method untuk membuat seluruh komponen GUI.

    def setup_ui(self): #Method ini digunakan untuk membuat seluruh tampilan form biodata.
        main_layout = QVBoxLayout() # QVBoxLayout() digunakan sebagai layout utama yang menyusun semua komponen dari atas ke bawah

        # kode dibawah digunakan untuk membuat textbox agar pengguna bisa menginput Nama
        self.nama_input = QLineEdit() #QLineEdit() digunakan untuk mengambil input dari pengguna
        self.nama_input.setPlaceholderText("Masukkan Nama")
        main_layout.addWidget(QLabel("Nama:"))
        main_layout.addWidget(self.nama_input) 

        # kode dibawah digunakan untuk membuat textbox agar pengguna bisa mengiput NIM
        self.nim_input = QLineEdit()
        self.nim_input.setPlaceholderText("Masukkan NIM")
        main_layout.addWidget(QLabel("NIM:"))
        main_layout.addWidget(self.nim_input)

        # kode dibawah digunakan untuk membuat textbox agar pengguna bisa menginput Kelas
        self.kelas_input = QLineEdit()
        self.kelas_input.setPlaceholderText("Contoh: TI-2A")
        main_layout.addWidget(QLabel("Kelas:"))
        main_layout.addWidget(self.kelas_input)

        # kode dibawah digunakan untuk membuat ComboBox agar pengguna bisa memilih Jenis Kelamin
        self.jk_combo = QComboBox() #semua box yang jika di tekan akan muncul beberapa pilihan box lagi
        self.jk_combo.addItems(["Laki-laki", "Perempuan"])
        main_layout.addWidget(QLabel("Jenis Kelamin:"))
        main_layout.addWidget(self.jk_combo)

        # kode dibawah ini merupakan tombol aksi 
        button_layout = QHBoxLayout()
        self.tampil_btn = QPushButton("Tampilkan") #untuk menampilkan data yang sudah di input
        self.reset_btn = QPushButton("Reset") #untuk meresek data yang sudah di input
        button_layout.addWidget(self.tampil_btn)
        button_layout.addWidget(self.reset_btn)
        main_layout.addLayout(button_layout)

        # Digunakan untuk menampilkan data hasil biodata yang telah diinput 
        self.hasil_label = QLabel("")
        main_layout.addWidget(QLabel("BIODATA"))
        main_layout.addWidget(self.hasil_label)

        # Menetapkan main_layout sebagai layout utama window.
        self.setLayout(main_layout)

        # Hubungkan tombol
        self.tampil_btn.clicked.connect(self.tampilkan_data) # menghubungkakn tombol tampilkan dengan hasil eksekusi dikode sebelumnya
        self.reset_btn.clicked.connect(self.reset_form) # menghubungkakn tombol reset dengan kode untuk mereset form

    def tampilkan_data(self): #Method ini digunakan untuk mengambil data dari form dan menampilkannya.
        nama = self.nama_input.text().strip()
        nim = self.nim_input.text().strip()
        kelas = self.kelas_input.text().strip()
        jk = self.jk_combo.currentText()

        # Validasi semua field harus diisi
        if not nama or not nim or not kelas:
            QMessageBox.warning(self, "Error", "Semua field harus diisi!")
            return

        # Tampilkan data
        hasil = f"Nama: {nama}\nNIM: {nim}\nKelas: {kelas}\nJenis Kelamin: {jk}"
        self.hasil_label.setText(hasil)
    
    # untuk menghapus semua input dari form 
    def reset_form(self):
        self.nama_input.clear()
        self.nim_input.clear()
        self.kelas_input.clear()
        self.jk_combo.setCurrentIndex(0)
        self.hasil_label.clear()

if __name__ == "__main__":
    app = QApplication(sys.argv) # untuk membuat sebuah program aplikasi
    window = BiodataForm() # yang mana didalamnya terdapat window untuk tampilan secara keseluruhan 
    window.show() # kemudian ditampilkan dengan .show()
    sys.exit(app.exec()) #dan dapat dijalankan sampai user menutupnya