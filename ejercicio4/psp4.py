import math
from ejercicio3.psp3 import busquedaInversaT


class regresionLineal(busquedaInversaT):
    """
    PSP 4 — Regresión Lineal, Correlación y Predicción al 70%.
    HEREDA de busquedaInversaT (ejercicio3.psp3),
    que a su vez hereda de integracionSimpson (ejercicio2.psp2).

    Cadena: regresionLineal → busquedaInversaT → integracionSimpson
    """

    def __init__(self, datos_x: list, datos_y: list, xk: float,
                 nivel: float = 0.70):
        
        super().__init__(p=0.35, dof=1.0)

        self.datos_x = [float(v) for v in datos_x]
        self.datos_y = [float(v) for v in datos_y]
        self.xk      = float(xk)
        self.nivel   = nivel
        self.n       = len(datos_x)

        # resultados
        self.r_xy      = 0.0
        self.r2        = 0.0
        self.tail_area = 0.0
        self.beta0     = 0.0
        self.beta1     = 0.0
        self.yk        = 0.0
        self.sigma     = 0.0
        self.rango     = 0.0
        self.UPI_70    = 0.0
        self.LPI_70    = 0.0

    def _media(self, datos):
        return sum(datos) / len(datos)

    def _calcular_correlacion(self):
        xbar = self._media(self.datos_x)
        ybar = self._media(self.datos_y)
        num  = sum((xi - xbar) * (yi - ybar)
                   for xi, yi in zip(self.datos_x, self.datos_y))
        denx = math.sqrt(sum((xi - xbar) ** 2 for xi in self.datos_x))
        deny = math.sqrt(sum((yi - ybar) ** 2 for yi in self.datos_y))
        self.r_xy = num / (denx * deny)
        self.r2   = self.r_xy ** 2

    def _calcular_tail_area(self):
        """
        Usa _integrar_hasta() heredado de busquedaInversaT → integracionSimpson
        para integrar la t-dist de 0 a x_t con dof = n-2.
        """
        dof        = self.n - 2
        x_t        = abs(self.r_xy) * math.sqrt(dof) / math.sqrt(1 - self.r2)
        self.dof   = float(dof)          
        p          = self._integrar_hasta(x_t)   
        self.tail_area = 1.0 - 2.0 * p

    def _calcular_regresion(self):
        xbar = self._media(self.datos_x)
        ybar = self._media(self.datos_y)
        sx2  = sum((xi - xbar) ** 2 for xi in self.datos_x)
        sxy  = sum((xi - xbar) * (yi - ybar)
                   for xi, yi in zip(self.datos_x, self.datos_y))
        self.beta1 = sxy / sx2
        self.beta0 = ybar - self.beta1 * xbar

    def _calcular_yk(self):
        self.yk = self.beta0 + self.beta1 * self.xk

    def _calcular_sigma(self):
        dof  = self.n - 2
        sres = sum((yi - self.beta0 - self.beta1 * xi) ** 2
                   for xi, yi in zip(self.datos_x, self.datos_y))
        self.sigma = math.sqrt(sres / dof)

    def _calcular_intervalo(self):
        """
        Usa calcularOperaciones() heredado de busquedaInversaT (psp3)
        para encontrar t(0.35, dof). El padre a su vez usa la integración
        de integracionSimpson (psp2).
        """
        dof              = self.n - 2
        self.dof         = float(dof)
        self.p_objetivo  = 0.5 - (1.0 - self.nivel) / 2.0  

        
        super().calcularOperaciones()
        t_val = self.resultado_x

        xbar = self._media(self.datos_x)
        sx2  = sum((xi - xbar) ** 2 for xi in self.datos_x)
        raiz = math.sqrt(1.0 + 1.0 / self.n +
                         (self.xk - xbar) ** 2 / sx2)

        self.rango  = t_val * self.sigma * raiz
        self.UPI_70 = self.yk + self.rango
        self.LPI_70 = self.yk - self.rango

    def calcularOperaciones(self):
        """Ejecuta todos los pasos de PSP 4 en orden."""
        self._calcular_correlacion()
        self._calcular_tail_area()
        self._calcular_regresion()
        self._calcular_yk()
        self._calcular_sigma()
        self._calcular_intervalo()
