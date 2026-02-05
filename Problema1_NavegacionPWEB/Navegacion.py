class NavegadorWeb:

    #agrupa datos(historial y pagina actual) y métodos (atras, adelante cargar)

    def __init__(self): #Constructor
        #self = el objeto actual, accedeer a metodos
        #pila páginas anteriores (lista como pila) ultima pagina visitada al final
        self.back_stack = []
        #pila páginas siguientes
        self.forward_stack = []
        #página actual
        self.current_page = None # no hay página cargada inicialmente
    
    def loadPage(self, url):
        """
        Carga una nueva página.
        Guarda la página actual en el historial anterior
        y limpia el historial de avance.
        """
        if self.current_page is not None: #si hay una página actual
            self.back_stack.append(self.current_page) # guarda la pagina actual en el historial anterior

        self.current_page = url #carga la nueva página
         # Limpia el historial de avance
        self.forward_stack.clear()

    def goBack(self):
        """
        Regresa a la página anterior si existe.
        """
        if not self.back_stack: #si la pila de páginas anteriores está vacía 
            print("No hay páginas anteriores.")
            return

        self.forward_stack.append(self.current_page) #guarda la página actual en el historial de avance antes de regresar
         # Regresa a la página anterior
         # saca la última página visitada de la pila de páginas anteriores  
        self.current_page = self.back_stack.pop()

    def goForward(self):
        """
        Avanza a la página siguiente si existe.
        """
        if not self.forward_stack: #si la pila de páginas siguientes está vacía
            print("No hay páginas siguientes.")
            return

        self.back_stack.append(self.current_page) #guarda la página actual en el historial anterior antes de avanzar
         # Avanza a la página siguiente
         # saca la última página visitada de la pila de páginas siguientes
        self.current_page = self.forward_stack.pop()

    def getCurrentPage(self):
        """
        Retorna la página actual.
        """
        return self.current_page

# ---------------------------
# Ejemplo de uso / pruebas
# ---------------------------
if __name__ == "__main__":
    navegador = NavegadorWeb() #crear instancia del navegador web

    navegador.loadPage("google.com") # cargar páginas apilando historial
    navegador.loadPage("youtube.com") 
    navegador.loadPage("github.com")

    print("Página actual:", navegador.getCurrentPage())

    navegador.goBack() # guarda pagina actual en historial de avance y regresa
    print("Página actual:", navegador.getCurrentPage())

    navegador.goBack() # guarda pagina actual en historial de avance y regresa
    print("Página actual:", navegador.getCurrentPage())

    navegador.goForward() # guarda pagina actual en historial anterior y avanza
    print("Página actual:", navegador.getCurrentPage())

    navegador.goBack() 
    print("Página actual:", navegador.getCurrentPage())
    navegador.goBack()  # Caso extremo: no hay páginas anteriores
