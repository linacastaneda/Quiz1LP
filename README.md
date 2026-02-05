**Estudiante:** Lina Castañeda  
**Universidad:** Sergio Arboleda  
**Carrera:** Ciencias de la Computación e Inteligencia Artificial  
**Docente:** Joaquin Fernando Sánchez Cifuentes  
**Materia:** Lenguajes De programación y Transducción  
**Año:** 2026


PROBLEMA 1: SISTEMA DE NAVEGACIÓN WEB

Descripción del problema

Se requiere implementar un sistema que simule la navegación de páginas web, permitiendo al usuario avanzar y retroceder entre páginas, de forma similar al funcionamiento de un navegador web moderno.
Solución planteada

Diseño (Diagrama)

![Flujo de Navegación](Problema1_NavegacionPWEB/Navegacion_DFlujo.png)

Para resolver este problema se implementó la clase NavegadorWeb, la cual gestiona la página actual y dos historiales (Pilas): uno para las páginas visitadas anteriormente y otro para las páginas que están adelante.

Estructuras de datos utilizadas

Se utilizaron pilas para representar los historiales de navegación,                                          ya que siguen el principio LIFO. La última página visitada es la primera en recuperarse al retroceder.



Funcionamiento general
El método loadPage guarda la página actual en el historial anterior y limpia el historial de avance. El método goBack mueve la página actual al historial de avance y recupera la última página del historial anterior. El método goForward mueve la página actual al historial anterior y recupera la última página del historial de avance.

PROBLEMA 2: FUNCIÓN DE AUTOCOMPLETAR

Descripción del problema

Se requiere implementar una función de autocompletar que, dado un prefijo, devuelva todas las palabras que comienzan con dicho prefijo, de forma similar a los motores de búsqueda y sistemas de sugerencias.

Diseño ( Diagrama)

![Estructura Trie](Problema2_FuncionAutocompletar/AutocompletyarD.png)
![Estructura Trie](Problema2_FuncionAutocompletar/Autocompletar_DFlujo.png)
 
Estructura de datos utilizada
Se utilizó un Trie, compuesto por nodos que contienen un diccionario de hijos y un indicador que marca el final de una palabra.

Justificación de la estructura de datos

En el Trie la complejidad de búsqueda depende únicamente de la longitud del prefijo y no del número total de palabras almacenadas. Esto permite obtener resultados de forma eficiente incluso cuando el conjunto de palabras es grande.

Funcionamiento general
Las palabras se insertan dinámicamente en el Trie utilizando el método insert. El método autocomplete recorre el árbol hasta el nodo correspondiente al prefijo ingresado. A partir de ese nodo, se realiza una búsqueda en profundidad para encontrar todas las palabras posibles que comiencen con dicho prefijo.
Se utiliza DFS (Depth First Search) para recorrer las ramas desde el nodo del prefijo y recolectar las palabras completas.

PROBLEMA 3: SISTEMA DE RECOMENDACIÓN DE PRODUCTOS

Descripción del problema

Se requiere implementar un sistema que recomiende productos a los usuarios basándose en las compras realizadas por otros usuarios, siguiendo el principio de “los usuarios que compraron X también compraron Y”.

Diseño(Diagrama) 
![Diagrama Recomendaciones](Problema3_RecomendacionProductos/RecomendaciónD.png)
Para cada usuario se almacena el conjunto de productos que ha comprado. Las recomendaciones se generan comparando los productos comprados por distintos usuarios y detectando coincidencias.


Estructuras de datos utilizadas
Se utilizó un diccionario para almacenar los usuarios y un conjunto de productos asociados a cada uno.

Justificación de las estructuras de datos

El diccionario permite acceder a la información de cada usuario. Los conjuntos permiten evitar productos duplicados y se pueden realizar operaciones de intersección y diferencia, usadas para identificar productos en común y recomendar únicamente aquellos que el usuario aún no ha adquirido.

Funcionamiento general
El método addPurchase registra la compra de un producto por parte de un usuario. El método getRecommendations compara los productos del usuario con los de otros usuarios y recomienda aquellos productos comprados por usuarios con intereses similares que el usuario aún no ha comprado.


