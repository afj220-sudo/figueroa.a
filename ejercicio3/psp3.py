import math

class integracionSimpson:
    """
    Integra numéricamente una función usando la Regla de Simpson compuesta.
    La subclase debe sobreescribir _funcion(xi) con la función a integrar.

    Atributos configurables:
        a     : límite inferior de integración (por defecto 0)
        b     : límite superior de integración (se establece en calcularOperaciones)
        E     : tolerancia de error
        dof   : grados de libertad (usado por la función t de Student)
    """

    def __init__(self, error: float = 0.00001):
        self.E   = error
        self.a   = 0.0        
        self.b   = 0.0        
        self.dof = 1.0        
        self.p_calculada = 0.0  

    def _funcion(self, xi: float) -> float:
        """
        Densidad de probabilidad de la distribución t de Student.
        Sobreescribir en subclases para otras funciones.
        """
        if xi == 0.0:
            return 0.0
        g1 = math.gamma((self.dof + 1) / 2)
        g2 = math.sqrt(self.dof * math.pi) * math.gamma(self.dof / 2)
        g3 = (1 + (xi ** 2) / self.dof) ** (-(self.dof + 1) / 2)
        return (g1 / g2) * g3


    def _simpson(self, n: int) -> float:
        """Regla de Simpson compuesta de a a b con n subintervalos (n par)."""
        if n % 2 != 0:
            n += 1                     
        h    = (self.b - self.a) / n
        suma = 0.0
        for i in range(n + 1):
            xi = self.a + i * h
            f  = self._funcion(xi)
            if i == 0 or i == n:
                m = 1
            elif i % 2 == 0:
                m = 2
            else:
                m = 4
            suma += (h / 3) * m * f
        return suma

    def integrar(self, limite_superior: float) -> float:
        """
        Integra de self.a a limite_superior.
        Devuelve el valor de la integral y lo guarda en self.p_calculada.
        """
        if limite_superior == self.a:
            self.p_calculada = 0.0
            return 0.0

        self.b  = limite_superior
        n       = 10
        prev    = self._simpson(n)
        while True:
            n   *= 2
            curr = self._simpson(n)
            if abs(prev - curr) < self.E:
                self.p_calculada = curr
                return curr
            prev = curr


class busquedaInversaT(integracionSimpson):
    """
    Hereda la integración de Simpson de integracionSimpson.
    Usa self.integrar(x_trial) —que llama a self._funcion()— para
    calcular p_calculada y ajusta x hasta que |p_calculada - p| < E.

    Parámetros
    ----------
    p   : probabilidad objetivo  (área de 0 a x)
    dof : grados de libertad de la distribución t
    """

    def __init__(self, p: float, dof: float, error: float = 0.00001):
        super().__init__(error=error)  
        self.p   = float(p)
        self.dof = float(dof)           
        self.x   = 0.0                

    def calcularOperaciones(self):
        """
        Busca x tal que  ∫₀ˣ t_dist(t, dof) dt  ≈  p
        usando el método de ajuste de paso con signo (PSP 3 — CMU Program 6).

        Llama a self.integrar() (heredado de integracionSimpson) para
        obtener p_calculada en cada iteración.
        """
        x_trial      = 1.0
        d            = 0.5

        self.integrar(x_trial)         
        error        = self.p_calculada - self.p
        signo_previo = 1 if error >= 0 else -1

        for _ in range(10_000):
            if abs(error) < self.E:
                break

            signo_actual = 1 if error >= 0 else -1

            
            if signo_actual != signo_previo:
                d /= 2

            signo_previo = signo_actual

            if error < 0:
                x_trial += d   
            else:
                x_trial -= d    

            if x_trial <= 0:
                x_trial = d / 2

            self.integrar(x_trial)
            error = self.p_calculada - self.p

        self.x = x_trial
