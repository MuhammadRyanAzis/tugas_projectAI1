print("Nomer 1")
x = 10
y = 1.2
all = [x,y]

print("tyoe of x:", type(x))
print("tyoe of y:", type(y))
print("tyoe of all:", type(all))

print("--------------------------------------------------")
print("Nomer 2")

list_belanja = ["beras", "minyak", "telur"]
list_belanja.append("gula")
list_belanja.append("kopi")
print(list_belanja) 
for x in list_belanja:
    print(x)
print("jumlah list belanja:", len(list_belanja))

print("--------------------------------------------------")
print("Nomer 3")

harga_belanja ={"beras": 12.000, "minyak": 17.000, "telur": 24.000, "gula":15.000, "kopi":20.000 }
list_harga = [harga_belanja[x] for x in list_belanja]
print("harga belanja:", list_harga)
total_harga = sum(list_harga)
print("total harga belanja:", total_harga)

print("--------------------------------------------------") 
print("Nomer 4")

def luas_keliling(panjang,lebar):
    luas = panjang * lebar
    keliling = 2 * (panjang + lebar)
    return luas, keliling

print("luas persegi panjang:", luas_keliling(10,5)[0])
print("kelilin persegi panjang:", luas_keliling(10,5)[0])

print("--------------------------------------------------")
print("Nomer 5")    

usia = int(input("Masukkan usia Anda: "))

if 0 <= usia <= 13:
    print("Anak")
elif 14 <= usia <= 24:
    print("Remaja")
elif 25 <= usia <= 49:
    print("Dewasa")
elif usia >= 50:
    print("Lansia")
else:
    print("Usia tidak valid")