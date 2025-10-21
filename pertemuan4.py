class PersegiPanjang:
    def __init__(self, Panjang, Lebar):
      self.panjang = Panjang 
      self.lebar = Lebar

    def keliling(self):
      return 2 * (self.panjang + self.lebar)

    def luas(self):
      return self.panjang * self.lebar

    def __str__(self):
       return f"Persegi Panjang, Panjang {self.panjang} cm, dan lebar {self.lebar} cm"


try:
   panjnag_input = int(input("Masukkan panjang (cm): "))
   lebar_input = int(input("Masukkan lebar (cm): "))

   pp = PersegiPanjang(panjnag_input, lebar_input)
   print("Keliling:", pp.keliling(), "cm")
   print("Luas:", pp.luas(), "cm^2")

except ValueError:
   print("Input harus berupa angka.")    
            