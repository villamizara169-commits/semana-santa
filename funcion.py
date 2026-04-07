agenda = {}

def agregar_contacto(nombre, telefono):
    agenda[nombre] = telefono

def buscar_contacto(nombre):
    return agenda.get(nombre, "No encontrado")

def eliminar_contacto(nombre):
    if nombre in agenda:
        del agenda[nombre]

