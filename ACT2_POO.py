class Persona: #Creacion de clase
    def __init__(self, nombre, edad): #Definiendo atributos con constructor init
        self.nombre = nombre #Atributo para nombre
        self.edad = edad #Atributo para edad

    def presentarse(self): #Definiendo metodo
        print(f"El nombre del estudiante es: {self.nombre} y su edad: {self.edad}")

class Estudiante(Persona): #Creando otra clase con herencia
    def __init__(self, nombre, edad, grado):
        super().__init__(nombre,edad) #Agregamos que atributo se heredara de la clase Persona
        self.grado = grado #Atributo para grado, pertenece solo a clase Estudiante
    
    def mostrar_grado(self): #Definiendo otro metodo para clase Estudiante
        print(f"El grado del estudiante es {self.grado}")

daniel = Estudiante("Daniel", 12, "6to") #Instanciando un objeto

daniel.presentarse() #Usando metodos
daniel.mostrar_grado()