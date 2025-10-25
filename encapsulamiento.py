class Coche:
    def __init__(self,marca,modelo, color):
        self.marca = marca #atributo publico
        self._modelo = modelo #atributo protegido
        self.__color = color #atributo privado

    def conducir(self):
        print(f'''\n Conduciendo coche:
            marca: {self.marca}
            modelo: {self._modelo}
            color: {self.__color}''')

#get --> Leer
    def get_marca(self):
        return self.marca
#set --> Modificar
    def set_marca(self, marca):
        self.marca = marca

    def get_modelo(self):
        return self._modelo

    def set_marca(self, modelo):
        self._modelo = modelo

    def get_color(self):
        return self.__color

    def set_color(self, color):
        self.__color = color

if __name__ == '__main__':
    coche1 = Coche('Toyota','Yaris','Azul')
    coche1.conducir()
    #No deberiamos acceder a los atributos que no sean publicos
    coche1.marca= 'Toyota 2' 
    coche1._modelo = 'Yaris 2' #Esto no es una buena practica
    # coche1.set_modelo = "yaris 2" #Buena practica
    coche1.__color = 'Azul 3' #Ignora la modificación
    coche1._Coche__color = 'Azul 4' #Modifica pero es una mala practica
    coche1.conducir()