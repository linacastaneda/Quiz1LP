class TrieNode:
    def __init__(self):
        self.children = {}   #  diccionario clave letra y valor otroTrieNode
        self.is_end = False  # indica si termina una palabra


class Trie: # todo el arbol
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word): # Inserta una palabra en el trie
        word = word.lower()
        act = self.root # empieza desde la raíz

        for char in word:# recorrer cada caracter de la palabra
            if char not in act.children: # si el caracter no está en los hijos del nodo actual
                act.children[char] = TrieNode() # crea un nuevo nodo TrieNode para ese caracter
            act = act.children[char]# avanza al nodo hijo correspondiente
        act.is_end = True

    def autocomplete(self, prefix): # Retorna una lista de palabras que comienzan con el prefijo dado
        prefix = prefix.lower() # Normalización
        if not prefix: return [] # Opcional: manejar prefijos vacíos
        current = self.root

        # Buscar el nodo donde termina el prefijo
        for char in prefix: # recorrer cada caracter del prefijo
            if char not in current.children: # si el caracter no está en los hijos del nodo actual
                return []  # no hay palabras con ese prefijo
            current = current.children[char] # avanza al nodo hijo correspondiente

        
        results = [] # lista para almacenar las palabras encontradas
        self._dfs(current, prefix, results) # realizar búsqueda en profundidad desde el nodo actual
        return results

    def _dfs(self, node, prefix, results): # búsqueda en profundidad para encontrar todas las palabras desde el nodo dado
        if node.is_end: # si el nodo actual marca el final de una palabra
            # agregar la palabra formada hasta ahora a los resultados
            results.append(prefix)

        for char, child in node.children.items(): # recorrer los hijos del nodo actual
            self._dfs(child, prefix + char, results) # llamar recursivamente para cada hijo, se construye la palabra agregando el caracter actual


if __name__ == "__main__":
    trie = Trie()

    palabras = ["casa", "carro", "carta", "camino", "perro"] # 
    for palabra in palabras:
        trie.insert(palabra)

    print(trie.autocomplete("ca"))   # ['casa', 'carro', 'carta', 'camino']
    print(trie.autocomplete("car"))  # ['carro', 'carta']
    print(trie.autocomplete("pe"))   # ['perro']
    print(trie.autocomplete("z"))    # []
