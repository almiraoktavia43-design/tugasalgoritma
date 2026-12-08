# SOAL 5 - ARSIP PESERTA PRAKTIKUM

peserta_awal = ["iyan", "agil", "cici"]
peserta_baru = "kanza"

# Menulis tiga nama awal
with open("peserta_praktikum.txt", "w", encoding="utf-8") as file:
    file.write("\n".join(peserta_awal) + "\n")

# Menambahkan satu nama baru
with open("peserta_praktikum.txt", "a", encoding="utf-8") as file:
    file.write(peserta_baru + "\n")

# Membaca seluruh isi file
with open("peserta_praktikum.txt", "r", encoding="utf-8") as file:
    isi = file.read()

# Menampilkan hasil
print("===== ARSIP PESERTA PRAKTIKUM =====")
print(isi)