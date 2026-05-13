from carro import Carro
from moto import Moto


def main():
    carro1 = Carro("Toyota", "Corolla", 2020, 4)
    moto1 = Moto("Honda", "CB500", 2019, 500)

    print(carro1)
    print(moto1)

if __name__ == "__main__":
    main()

