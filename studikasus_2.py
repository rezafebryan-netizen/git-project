import numpy as np

nilaiujian = np.array([85, 78, 90, 88, 92, 76, 95, 80, 83, 89,
                        91, 77, 84, 86, 94, 75, 79, 82, 81, 96,
                        87, 93, 70, 68, 99, 73, 97, 98, 72, 74])

nilaiurut = np.sort(nilaiujian)[::-1]

limaterbesar = nilaiurut[:5]

print("Nilai ujian seluruh siswa :", nilaiujian)
print("Urutan nilai ujian dari yang terbesar ke terkecil:", nilaiurut)
print("5 Nilai terbesar:", limaterbesar)
