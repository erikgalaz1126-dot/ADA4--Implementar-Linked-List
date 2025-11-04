# MyLinkedList.py

class Node:
    def __init__(self, data):
        self.data = data    
        self.next = None    
class MyLinkedList:
    def __init__(self):
        self.head = None    

    def insert_at_start(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert_at_end(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node

    def delete_from_start(self):
        if self.head is None:
            print("La lista está vacía. Nada que eliminar.")
        else:
            self.head = self.head.next
            print("Primer nodo eliminado.")

    def delete_from_end(self):
        if self.head is None:
            print("La lista está vacía. Nada que eliminar.")
        elif self.head.next is None:
            self.head = None
            print("Último nodo eliminado. La lista queda vacía.")
        else:
            current = self.head
            while current.next.next:
                current = current.next
            current.next = None
            print("Último nodo eliminado.")

    def search(self, value):
        current = self.head
        position = 0
        while current:
            if current.data == value:
                print(f"Valor '{value}' encontrado en posición {position}.")
                return
            current = current.next
            position += 1
        print(f"Valor '{value}' no encontrado en la lista.")

    def display(self):
        if self.head is None:
            print("La lista está vacía.")
            return
        current = self.head
        print("Lista enlazada:", end=" ")
        while current:
            print(current.data, end=" ")
            current = current.next
        print()  

if __name__ == "__main__":
    lista = MyLinkedList()
    opcion = -1

    while opcion != 0:
        print("\n--- Menú de Lista Enlazada ---")
        print("1. Insertar al inicio")
        print("2. Insertar al final")
        print("3. Eliminar del inicio")
        print("4. Eliminar del final")
        print("5. Buscar elemento")
        print("6. Mostrar lista")
        print("0. Salir")
        try:
            opcion = int(input("Elige una opción: "))
        except ValueError:
            print("Entrada no válida. Ingresa un número.")
            continue

        if opcion == 1:
            valor = input("Valor a insertar al inicio: ")
            lista.insert_at_start(valor)
        elif opcion == 2:
            valor = input("Valor a insertar al final: ")
            lista.insert_at_end(valor)
        elif opcion == 3:
            lista.delete_from_start()
        elif opcion == 4:
            lista.delete_from_end()
        elif opcion == 5:
            valor = input("Valor a buscar en la lista: ")
            lista.search(valor)
        elif opcion == 6:
            lista.display()
        elif opcion == 0:
            print("Saliendo del programa...")
        else:
            print("Opción no reconocida. Intenta de nuevo.")
