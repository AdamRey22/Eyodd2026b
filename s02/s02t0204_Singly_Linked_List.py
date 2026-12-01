# Importando class Node
from s02t0201_linked_list import Node


# Creando la clase de una lista enlazada
class SinglyLinkedList:
    # Constructor de la clase de una lista enlazada
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    # Busqueda de datos en la lista
    def search(self, data):
        if self.head is None:
            return None

        target = data.lower() if isinstance(data, str) else data
        for value in self.head.iter():
            if value.lower() == data.lower():
                return value
        return None

    # Metodo de insercion de Nodo en la lista
    def append(self, data):
        new_node = Node(data)

        if self.tail:
            self.tail.next = new_node
            self.tail = new_node
        else:
            self.tail = new_node
            self.head = new_node

        self.size += 1

    # Insertando en posicion intermedia
    def append_at_location(self, data, index):
        if index < 1 or index > self.size + 1:
            raise IndexError(f"Indice {index} fuera de rango")

        new_node = Node(data)

        # Insertar al inicio
        if index == 1:
            new_node.next = self.head
            self.head = new_node
            if self.tail is None:
                self.tail = new_node
            self.size += 1
            return

        current = self.head
        prev = None
        position = 1

        while current is not None and position < index:
            prev = current
            current = current.next
            position += 1

        # Si llegamos al final
        if current is None:
            prev.next = new_node
            self.tail = new_node
            self.size += 1
            return

        # Si llegamos a una posicion intermedia
        new_node.next = current
        prev.next = new_node
        self.size += 1

    def print_list(self):
        current = self.head
        while current:
            print(current.data)
            current = current.next


def main():
    my_list = SinglyLinkedList()
    my_list.append("Strong bread flour")
    my_list.append("Fresh baker's yeast")
    my_list.append("Sugar")
    my_list.append("Eggs")
    my_list.print_list()

    print("\n Insertando dato intermedio")
    my_list.append_at_location("salt", 2)
    my_list.print_list()

    print("\n Probando busqueda")
    data_to_search = ["salt", "pepper", "sugar"]
    for data in data_to_search:
        found_value = my_list.search(data)
        if found_value is not None:
            print(f"🟢 Se encontro en la lista: {found_value}")
        else:
            print(f"🔴 No se encontro en la lista: {data}")


if __name__ == "__main__":
    main()