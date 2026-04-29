from points import Point, Line

# Nokta dosyasını okuyan fonksiyon
def read_point_file(filename):
    with open(filename, 'r', encoding='utf-8') as f:
        data = f.readlines()
        # İlk satırı kontrol et, eğer 'point' yazıyorsa işle
        if data[0].strip() == 'point':
            count = int(data[1].strip()) # Kaç nokta olduğu [cite: 22]
            for i in range(2, 2 + count):
                parts = data[i].strip().split(',') # Virgülleri ayır [cite: 22]
                # Nokta nesnesi oluştur (x, y, isim)
                p = Point(float(parts[0]), float(parts[1]), parts[2])
                print(p)

# Dosyayı okumayı dene (dosya adın neyse onu yaz)
# read_point_file('point1.txt')
