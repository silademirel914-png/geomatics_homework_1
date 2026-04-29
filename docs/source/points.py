class Point:
    """
    Bir noktayı temsil eden sınıf. [cite: 23, 29]
    """
    def __init__(self, x, y, name=""):
        """
        Nokta özelliklerini başlatır. [cite: 25]
        :param x: X koordinatı
        :param y: Y koordinatı
        :param name: Noktanın ismi (Örn: Bölüm Binası) [cite: 22]
        """
        self.x = x
        self.y = y
        self.name = name

    def __str__(self):
        return f"Nokta {self.name}: ({self.x}, {self.y})"

class Line:
    """
    Noktalardan oluşan bir çizgiyi temsil eden sınıf. [cite: 27, 29]
    """
    def __init__(self, line_name):
        """
        Çizgi özelliklerini başlatır. [cite: 25]
        :param line_name: Çizginin adı (Örn: Ana yol) 
        """
        self.line_name = line_name
        self.points = [] # Nokta nesnelerini tutacak liste

    def add_point(self, point_object):
        """
        Çizgiye yeni bir Point nesnesi ekler. [cite: 21, 27]
        """
        self.points.append(point_object)

    def total_points(self):
        return len(self.points)
