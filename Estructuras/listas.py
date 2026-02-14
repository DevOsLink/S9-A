# LISTA = ordenada + mutable + indexada
estudiantes = ["Ana", "Luis", "Marta"]
print("Inicial:", estudiantes)

# Acceso por índice (0,1,2...)
print("Primero:", estudiantes[2])

# Modificar (mutable)
estudiantes[1] = "Luis Alberto"
print("Modificada:", estudiantes)

# Agregar al final
estudiantes.append("Kevin")
print("Con append:", estudiantes)

# Eliminar por valor
estudiantes.remove("Marta")
print("Con remove:", estudiantes)

# Eliminar por índice y recuperar elemento
ultimo = estudiantes.pop()
print("Pop devuelve:", ultimo)
print("Lista final:", estudiantes)