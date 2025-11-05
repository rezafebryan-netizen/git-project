import numpy as np

keuntungan = np.array([12, 15, 9, 14, 18, 20, 13, 11, 17, 16, 10, 19, 8, 14])

rata_rata = np.mean(keuntungan)

tertinggi = np.max(keuntungan)
terendah = np.min(keuntungan)

hari_tertinggi = np.argmax(keuntungan) + 1  
hari_terendah = np.argmin(keuntungan) + 1

print("Keuntungan harian selama 14 hari (juta rupiah):")
print(keuntungan)
print("\nRata-rata keuntungan harian:", round(rata_rata, 2), "juta rupiah")
print("Keuntungan tertinggi :", tertinggi, "juta rupiah (hari ke-", hari_tertinggi, ")")
print("Keuntungan terendah  :", terendah, "juta rupiah (hari ke-", hari_terendah, ")")
