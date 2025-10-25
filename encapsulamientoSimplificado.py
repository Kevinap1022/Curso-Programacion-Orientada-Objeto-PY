class Coche:
    def __init__(self,marca,modelo, color):
        self._marca = marca #atributo publico
        self._modelo = modelo #atributo protegido
        self.__color =color #atributo privado

    def conducir(self):
        print(f'''\n Condunciendo coche:
            marca: {self._marca}
            modelo: {self._modelo}
            color: {self.__color}''')

    @property
    def marca(self):
        return self._marca

    @marca.setter
    def marca(self, marca):
        self._marca = marca

    @property
    def modelo(self):
        return self._modelo

    @modelo.setter
    def modelo(self, modelo):
        self._modelo = modelo

    @property
    def color(self):
        return self.__color

    @color.setter
    def color(self, color):
        self.__color = color

if __name__ == '__main__':
    coche1 = Coche('Toyota','Yaris','Azul')
    coche1.marca = "Nissan" #modificar
    marca = coche1.marca #obtener
    #mostrar info
    coche1.conducir()

