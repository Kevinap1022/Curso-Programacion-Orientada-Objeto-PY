class Aritmetica:
    def __init__(self, operando1):
        self.operando1 = operando1
    #Podemos tener valores por defecto
    def __init__(self, operando1 = None, operando2 = None):
        self.operando1 = operando1
        self.operando2 = operando2
    def sumar(self):
        resultado = self.operando1 + self.operando2
        print(f"Resultado suma: {resultado}")
    def restar(self):
        resultado = self.operando1 + self.operando2
        print(f"Resultado resta: {resultado}")
    def multiplicar(self):
        resultado = self.operando1 + self.operando2
        print(f"Resultado multiplicacion: {resultado}")

if __name__ == "__main__":
    print("*** Ejemplo clase aritmetica ***")
    print("primer objeto")
    aritmetica1 = Aritmetica(10, 15)
    aritmetica1.sumar()
    aritmetica1.restar()
    #Segundo objeto
    print("Segundo objeto")
    aritmetica2 = Aritmetica(10,32)
    aritmetica2.sumar()
    aritmetica2.restar()
    #Tercer objeto
    print("Tercer objeto")
    aritmetica3 = Aritmetica(50, 2)
    aritmetica3.sumar()
    aritmetica3.restar()
    #Cuarto objeto
    print("Cuarto objeto")
    aritmetica4 = Aritmetica(operando1= 5, operando2= 6)
    aritmetica4.sumar()
    aritmetica4.restar()