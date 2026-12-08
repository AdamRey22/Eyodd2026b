#importar el elemento nodo
from s02t0201_linked_list import Node

# empezar la definicion de stack
class Stack:
    def __init__(self):
        self.top = None
        self.size = 0

    #verifica si esta vacia 
    def is_empty(self):
        return self.size == 0

    #metodo push
    def push(self, data):
        new_Node = Node(data)
        new_Node.next = self.top
        self.top = new_Node
        self.size += 1

    #metodo pop
    def pop(self):
        #si esta vacio el stack
        if self.is_empty():
            return None
        #tomo la referencia del top
        popped_value = self.top.data
        self.top = self.top.next
        self.size -= 1
        return popped_value

    #peek()
    #la operacion peek nos permite
    #inspeccionar el elemento del top
    #sin retirar
    def peek(self):
        if self.is_empty():
            return None
        return self.top.data

    #Borrado de la pila
    def clear(self):
        self.top = None
        self.size = 0

    #Retorna el tamaño de la pila
    def get_size(self):
        return self.size

    #imprime el stack
    def print_stack(self):
        current = self.top
        stack_values = []
        while current:
            stack_values.append(current.data)
            current = current.next
        print(stack_values)

#crear una funcion principal
def main():
    #creo el stack
    book_Stack = Stack()
    # Agregar
    book_Stack.push("Investor Coach")
    book_Stack.push("Vivir de las Fibras")
    book_Stack.push("Pequeño Cerdo capitalista")
    book_Stack.push("Money Coach")
    book_Stack.push("Padre rico padre pobre")

    # Orden para leer los libros
    print("Para volverte un maestro")
    print("de las finanzas personales")
    print("debes leer los libros en el siguiente orden:")

    while not book_Stack.is_empty():
        print(book_Stack.pop())

if __name__ == "__main__":
    main()