class Data:
    """
    Clase con métodos para operaciones y manipulaciones de estructuras de datos.
    Incluye implementaciones y algoritmos para arreglos, listas y otras estructuras.
    """
    
    def invertir_lista(self, lista):
        """
        Invierte el orden de los elementos en una lista sin usar reversed() o lista[::-1].
        
        Args:
            lista (list): Lista a invertir
            
        Returns:
            list: Lista con los elementos en orden inverso
        """
        lista_invertida=[]

        for i in range(len(lista) - 1, -1, -1):
            lista_invertida.append(lista[i])

        return lista_invertida
    
    def buscar_elemento(self, lista, elemento):
        """
        Busca un elemento en una lista y devuelve su índice (o -1 si no existe).
        Implementación manual sin usar index().
        
        Args:
            lista (list): Lista donde buscar
            elemento: Elemento a buscar
            
        Returns:
            int: Índice del elemento o -1 si no se encuentra
        """
        for i in range(len(lista)):
            if lista[i] == elemento:
                return i
        return -1  
    
    def eliminar_duplicados(self, lista):
        """
        Elimina elementos duplicados de una lista sin usar set().
        Mantiene el orden original de aparición.
        
        Args:
            lista (list): Lista con posibles duplicados
            
        Returns:
            list: Lista sin elementos duplicados
        """
        lista_sin_duplicados = []

        for elem in lista:
            if not any(e is elem or e == elem and type(e) == type(elem) for e in lista_sin_duplicados):
                lista_sin_duplicados.append(elem)

        return lista_sin_duplicados
    
    def merge_ordenado(self, lista1, lista2):
        """
        Combina dos listas ordenadas en una sola lista ordenada.
        
        Args:
            lista1 (list): Primera lista ordenada
            lista2 (list): Segunda lista ordenada
            
        Returns:
            list: Lista combinada y ordenada
        """
        i, j = 0, 0 
        lista_final = []

        while i < len(lista1) and j < len(lista2):
            if lista1[i] <= lista2[j]:
                lista_final.append(lista1[i])
                i += 1
            else:
                lista_final.append(lista2[j])
                j += 1

        
        while i < len(lista1):
            lista_final.append(lista1[i])
            i += 1

        while j < len(lista2):
            lista_final.append(lista2[j])
            j += 1

        return lista_final
    
    def rotar_lista(self, lista, k):
        """
        Rota los elementos de una lista k posiciones a la derecha.
        
        Args:
            lista (list): Lista a rotar
            k (int): Número de posiciones a rotar
            
        Returns:
            list: Lista rotada
        """
        n = len(lista)
        if n == 0:
            return []

        
        k = k % n  

        lista_rotada = [0] * n  

        
        for i in range(n):
            nueva_pos = (i + k) % n
            lista_rotada[nueva_pos] = lista[i]

        return lista_rotada
    
    def encuentra_numero_faltante(self, lista):
        """
        Encuentra el número faltante en una lista de enteros del 1 al n.
        
        Args:
            lista (list): Lista de enteros del 1 al n con un número faltante
            
        Returns:
            int: El número que falta en la secuencia
        """
        n = len(lista) + 1
        suma_esperada = n * (n + 1) // 2 
        suma_real = sum(lista)
        return suma_esperada - suma_real
    
    def es_subconjunto(self, conjunto1, conjunto2):
        """
        Verifica si conjunto1 es subconjunto de conjunto2 sin usar set.
        
        Args:
            conjunto1 (list): Posible subconjunto
            conjunto2 (list): Conjunto principal
            
        Returns:
            bool: True si conjunto1 es subconjunto de conjunto2, False en caso contrario
        """
        for elem in conjunto1:
            if elem not in conjunto2:  # si algún elemento no está, no es subconjunto
                return False
        return True
    
    def implementar_pila(self):
        """
        Implementa una estructura de datos tipo pila (stack) usando listas.
        
        Returns:
            dict: Diccionario con métodos push, pop, peek y is_empty
        """
        pila = []  # lista interna que actuará como pila

        def push(elemento):
            """Agrega un elemento al tope de la pila"""
            pila.append(elemento)

        def pop():
            """Saca y devuelve el último elemento agregado (o None si está vacía)"""
            if not pila:
                return None
            return pila.pop()

        def peek():
            """Devuelve el último elemento sin quitarlo (o None si está vacía)"""
            if not pila:
                return None
            return pila[-1]

        def is_empty():
            """Devuelve True si la pila está vacía"""
            return len(pila) == 0

        return {
            "push": push,
            "pop": pop,
            "peek": peek,
            "is_empty": is_empty
        }
    
    def implementar_cola(self):
        """
        Implementa una estructura de datos tipo cola (queue) usando listas.
        
        Returns:
            dict: Diccionario con métodos enqueue, dequeue, peek y is_empty
        """
        cola = []  # lista interna que actuará como cola

        def enqueue(elemento):
            """Agrega un elemento al final de la cola"""
            cola.append(elemento)

        def dequeue():
            """Saca y devuelve el primer elemento agregado (o None si está vacía)"""
            if not cola:
                return None
            return cola.pop(0)  # elimina el primero

        def peek():
            """Devuelve el primer elemento sin quitarlo (o None si está vacía)"""
            if not cola:
                return None
            return cola[0]

        def is_empty():
            """Devuelve True si la cola está vacía"""
            return len(cola) == 0

        return {
            "enqueue": enqueue,
            "dequeue": dequeue,
            "peek": peek,
            "is_empty": is_empty
        }
    
    def matriz_transpuesta(self, matriz):
        """
        Calcula la transpuesta de una matriz.
        
        Args:
            matriz (list): Lista de listas que representa una matriz
            
        Returns:
            list: Matriz transpuesta
        """
        if not matriz:  
            return []

        filas = len(matriz)
        columnas = len(matriz[0])

        
        transpuesta = [[0] * filas for _ in range(columnas)]

        
        for i in range(filas):
            for j in range(columnas):
                transpuesta[j][i] = matriz[i][j]

        return transpuesta