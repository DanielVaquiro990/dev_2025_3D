import math
class Stats:
    def promedio(self, numeros):
        """
        Calcula la media aritmética de una lista de números.
        
        Args:
            numeros (list): Lista de números
            
        Returns:
            float: La media aritmética de los números
            
        Ejemplo:
            promedio([1, 2, 3, 4, 5]) -> 3.0
        """
        if not numeros:
            return 0  
        
        return sum(numeros) / len(numeros)
    
    def mediana(self, numeros):
        """
        Encuentra el valor mediano de una lista de números.
        Para listas con número par de elementos, retorna el promedio de los dos valores centrales.
        
        Args:
            numeros (list): Lista de números
            
        Returns:
            float: El valor mediano
            
        Ejemplo:
            mediana([1, 2, 3, 4, 5]) -> 3.0
            mediana([1, 2, 3, 4]) -> 2.5
        """
        if not numeros:
            return 0  
        
        numeros_ordenados = sorted(numeros)
        n = len(numeros_ordenados)
        medio = n // 2
        
        if n % 2 == 0:  # cantidad par
            return (numeros_ordenados[medio - 1] + numeros_ordenados[medio]) / 2
        else:           # cantidad impar
            return numeros_ordenados[medio]
    
    def moda(self, numeros):
        """
        Encuentra el valor que aparece con mayor frecuencia en la lista.
        Si hay empate, retorna el primer valor encontrado.
        
        Args:
            numeros (list): Lista de números
            
        Returns:
            number: El valor más frecuente
            
        Ejemplo:
            moda([1, 2, 2, 3, 3, 3]) -> 3
        """
        if not numeros:
            return None  # lista vacía

        contador = {}  # diccionario para contar ocurrencias

        # Contar cada número
        for num in numeros:
            if num in contador:
                contador[num] += 1
            else:
                contador[num] = 1

        # Encontrar el número con mayor frecuencia
        max_ocurrencias = -1
        valor_moda = None
        for num in numeros:  # recorremos en orden para respetar el primero en caso de empate
            if contador[num] > max_ocurrencias:
                max_ocurrencias = contador[num]
                valor_moda = num

        return valor_moda
    
    def desviacion_estandar(self, numeros):
        """
        Calcula la desviación estándar de una lista de números.
        Usa la fórmula de desviación estándar poblacional.
        
        Args:
            numeros (list): Lista de números
            
        Returns:
            float: La desviación estándar
            
        Ejemplo:
            desviacion_estandar([1, 2, 3, 4, 5]) -> 1.41...
        """
        if not numeros:
            return 0.0  # lista vacía

        n = len(numeros)
        media = sum(numeros) / n

        suma_cuadrados = sum((x - media) ** 2 for x in numeros)

        desviacion = math.sqrt(suma_cuadrados / n)
        return desviacion
    
    def varianza(self, numeros):
        """
        Calcula la varianza de una lista de números.
        La varianza es el cuadrado de la desviación estándar.
        
        Args:
            numeros (list): Lista de números
            
        Returns:
            float: La varianza
            
        Ejemplo:
            varianza([1, 2, 3, 4, 5]) -> 2.0
        """
        if not numeros:
            return 0  # o None
        
        n = len(numeros)
        media = sum(numeros) / n
        return sum((x - media) ** 2 for x in numeros) / n
    
    def rango(self, numeros):
        """
        Calcula el rango (diferencia entre el valor máximo y mínimo).
        
        Args:
            numeros (list): Lista de números
            
        Returns:
            number: La diferencia entre max y min
            
        Ejemplo:
            rango([1, 5, 3, 9, 2]) -> 8
        """
        if not numeros:
            return 0  # o None
        return max(numeros) - min(numeros)
        