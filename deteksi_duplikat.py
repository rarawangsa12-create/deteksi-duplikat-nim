# Program Deteksi NIM Mahasiswa Duplikat

nim_mahasiswa = [
    "23001",
    "23002",
    "23003",
    "23002",
    "23004"
]

nim_terlihat = set()
nim_duplikat = set()

for nim in nim_mahasiswa:
    if nim in nim_terlihat:
        nim_duplikat.add(nim)
    else:
        nim_terlihat.add(nim)

print("Daftar NIM Mahasiswa:", nim_mahasiswa)
print("NIM yang duplikat:", sorted(nim_duplikat))
