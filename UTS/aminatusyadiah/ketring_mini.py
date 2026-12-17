from abc import ABC, abstractmethod

class Pesanan(ABC):
    @abstractmethod
    def total(self) -> int:
        ...

class Lauk(Pesanan):
    def __init__(self, nama: str, harga: int, porsi: int) -> None:
        if porsi <= 0:
            raise ValueError("porsi harus lebih dari 0")
        self.nama = nama
        self.harga = harga
        self.porsi = porsi

    def total(self) -> int:
        # TODO: harga * porsi
        ...

class Paket(Pesanan):
    def __init__(self, nama: str, porsi: int) -> None:
        # TODO: validasi porsi, simpan daftar lauk
        ...

    def total(self) -> int:
        # TODO: jumlahkan total lauk x porsi
        ...
