import re
class Strings:
    """
    Clase con métodos para manipulación y operaciones con cadenas de texto.
    Incluye funciones para manipular, validar y transformar strings.
    """
    
    def es_palindromo(self, texto):
        """
        Verifica si una cadena es un palíndromo (se lee igual de izquierda a derecha y viceversa).
        
        Args:
            texto (str): Cadena a verificar
            
        Returns:
            bool: True si es palíndromo, False en caso contrario
        """
        # Normalizar el texto: minúsculas y sin espacios
        texto_normalizado = ''.join(c.lower() for c in texto if c.isalnum())

        # Verificar si es igual al revés
        return texto_normalizado == texto_normalizado[::-1]
    
    def invertir_cadena(self, texto):
        """
        Invierte una cadena de texto sin usar slicing ni reversed().
        
        Args:
            texto (str): Cadena a invertir
            
        Returns:
            str: Cadena invertida
        """
        resultado = ""
        for caracter in texto:
            resultado = caracter + resultado  # Prepend: añade al inicio
        return resultado
    
    def contar_vocales(self, texto):
        """
        Cuenta el número de vocales en una cadena.
        
        Args:
            texto (str): Cadena para contar vocales
            
        Returns:
            int: Número de vocales en la cadena
        """
        vocales = "aeiouAEIOU"
        contador = 0
        for c in texto:
            if c in vocales:
                contador += 1
        return contador
    
    def contar_consonantes(self, texto):
        """
        Cuenta el número de consonantes en una cadena.
        
        Args:
            texto (str): Cadena para contar consonantes
            
        Returns:
            int: Número de consonantes en la cadena
        """
        vocales = "aeiouAEIOU"
        contador = 0
        for c in texto:
            if c.isalpha() and c not in vocales:
                contador += 1
        return contador
    
    def es_anagrama(self, texto1, texto2):
        """
        Verifica si dos cadenas son anagramas (contienen exactamente los mismos caracteres).
        
        Args:
            texto1 (str): Primera cadena
            texto2 (str): Segunda cadena
            
        Returns:
            bool: True si son anagramas, False en caso contrario
        """
        t1 = ''.join(c.lower() for c in texto1 if c.isalnum())
        t2 = ''.join(c.lower() for c in texto2 if c.isalnum())
        
        # Comparar caracteres ordenados
        return sorted(t1) == sorted(t2)
    
    def contar_palabras(self, texto):
        """
        Cuenta el número de palabras en una cadena.
        
        Args:
            texto (str): Cadena para contar palabras
            
        Returns:
            int: Número de palabras en la cadena
        """
        if not texto or texto.strip() == "":
            return 0
        
        # Dividir por espacios y filtrar cadenas vacías
        palabras = [p for p in texto.split() if p]
        return len(palabras)
    
    def palabras_mayus(self, texto):
        """
        Pon en Mayuscula la primera letra de cada palabra en una cadena.
        
        Args:
            texto (str): Cadena
            
        Returns:
            str: Cadena con la primera letra de cada palabra en mayúscula
        """
        def capitalizar(match):
            palabra = match.group(0)
            return palabra[0].upper() + palabra[1:].lower() if palabra else ''
        
        # Reemplazar cada palabra encontrada por su versión capitalizada
        return re.sub(r'\S+', capitalizar, texto)
    
    def eliminar_espacios_duplicados(self, texto):
        """
        Elimina espacios duplicados en una cadena.
        
        Args:
            texto (str): Cadena con posibles espacios duplicados
            
        Returns:
            str: Cadena sin espacios duplicados
        """
        return re.sub(r'\s+', ' ', texto)
    
    def es_numero_entero(self, texto):
        """
        Verifica si una cadena representa un número entero sin usar isdigit().
        
        Args:
            texto (str): Cadena a verificar
            
        Returns:
            bool: True si la cadena representa un número entero, False en caso contrario
        """
        if not texto:
            return False
        
        texto = texto.strip()
        
        if texto[0] in '+-':  # signo opcional
            texto = texto[1:]
        
        if not texto:
            return False  # solo tenía el signo
        
        for c in texto:
            if c < '0' or c > '9':
                return False
        return True
    
    def cifrar_cesar(self, texto, desplazamiento):
        """
        Aplica el cifrado César a una cadena de texto.
        
        Args:
            texto (str): Cadena a cifrar
            desplazamiento (int): Número de posiciones a desplazar cada letra
            
        Returns:
            str: Cadena cifrada
        """
        resultado = ""
        for c in texto:
            if 'a' <= c <= 'z':
                resultado += chr((ord(c) - ord('a') + desplazamiento) % 26 + ord('a'))
            elif 'A' <= c <= 'Z':
                resultado += chr((ord(c) - ord('A') + desplazamiento) % 26 + ord('A'))
            else:
                resultado += c  # otros caracteres sin cambios
        return resultado
    
    def descifrar_cesar(self, texto, desplazamiento):
        """
        Descifra una cadena cifrada con el método César.
        
        Args:
            texto (str): Cadena cifrada
            desplazamiento (int): Número de posiciones que se desplazó cada letra
            
        Returns:
            str: Cadena descifrada
        """
        resultado = ""
        for c in texto:
            if 'a' <= c <= 'z':
                resultado += chr((ord(c) - ord('a') - desplazamiento) % 26 + ord('a'))
            elif 'A' <= c <= 'Z':
                resultado += chr((ord(c) - ord('A') - desplazamiento) % 26 + ord('A'))
            else:
                resultado += c  # otros caracteres sin cambios
        return resultado
    
    def encontrar_subcadena(self, texto, subcadena):
        """
        Encuentra todas las posiciones de una subcadena en un texto sin usar find() o index().
        
        Args:
            texto (str): Cadena principal
            subcadena (str): Subcadena a buscar
            
        Returns:
            list: Lista con las posiciones iniciales de cada ocurrencia
        """
        posiciones = []
        n = len(texto)
        m = len(subcadena)
        
        if m == 0 or n == 0 or m > n:
            return posiciones
        
        for i in range(n - m + 1):
            if texto[i:i+m] == subcadena:
                posiciones.append(i)
        
        return posiciones