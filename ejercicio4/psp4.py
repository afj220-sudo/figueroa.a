import math
from ejercicio3.psp3 import busquedaInversaT, integracionSimpson

class regresionLineal:
    """
    Dado un conjunto de n pares (x, y) y un valor de estimación xk, calcula:

        r_xy      correlación de Pearson
        r2        coeficiente de determinación
        tail_area área de cola (significancia de la correlación)
        beta0     intercepto de la regresión
        beta1     pendiente de la regresión
        yk        predicción  yk = beta0 + beta1·xk
        rango     semiancho del intervalo de predicción al 70 %
        UPI_70    límite superior del intervalo
        LPI_70    límite inferior del intervalo
    """

    def __init__(self,
                 x: list[float],
                 y: list[float],
                 xk: float,
                 nivel: float = 0.70,
                 error: float = 0.00001):
        self.x     = [float(v) for v in x]
        self.y     = [float(v) for v in y]
        self.xk    = float(xk)
        self.nivel = nivel        
        self.E     = error
        self.n     = len(x)

        # resultados
        self.r_xy     = 0.0
        self.r2       = 0.0
        self.tail_area= 0.0
        self.beta0    = 0.0
        self.beta1    = 0.0
        self.yk       = 0.0
        self.sigma    = 0.0
        self.rango    = 0.0
        self.UPI_70   = 0.0
        self.LPI_70   = 0.0

    def _media(self, datos: list[float]) -> float:
        return sum(datos) / len(datos)

    def _calcular_correlacion(self):
        xbar = self._media(self.x)
        ybar = self._media(self.y)

        num   = sum((xi - xbar) * (yi - ybar) for xi, yi in zip(self.x, self.y))
        den_x = math.sqrt(sum((xi - xbar) ** 2 for xi in self.x))
        den_y = math.sqrt(sum((yi - ybar) ** 2 for yi in self.y))

        self.r_xy = num / (den_x * den_y)
        self.r2   = self.r_xy ** 2

    def _calcular_tail_area(self):
        """
        Paso 1 : x_t = |r_xy| · sqrt(n-2) / sqrt(1 - r²)
        Paso 2 : integrar t-dist de 0 a x_t  con dof = n-2  (usando PSP2)
        Paso 3 : tail_area = 1 - 2·p
        """
        dof = self.n - 2
        x_t = abs(self.r_xy) * math.sqrt(dof) / math.sqrt(1 - self.r2)

        integrador       = integracionSimpson(error=self.E)
        integrador.dof   = float(dof)
        p                = integrador.integrar(x_t)

        self.tail_area = 1.0 - 2.0 * p

    def _calcular_regresion(self):
        xbar = self._media(self.x)
        ybar = self._media(self.y)

        sx2 = sum((xi - xbar) ** 2 for xi in self.x)
        sxy = sum((xi - xbar) * (yi - ybar)
                  for xi, yi in zip(self.x, self.y))

        self.beta1 = sxy / sx2
        self.beta0 = ybar - self.beta1 * xbar

    def _calcular_yk(self):
        self.yk = self.beta0 + self.beta1 * self.xk

    def _calcular_sigma(self):
        """
        σ = sqrt( 1/(n-2) · Σ(yi - β0 - β1·xi)² )
        """
        dof  = self.n - 2
        sres = sum((yi - self.beta0 - self.beta1 * xi) ** 2
                   for xi, yi in zip(self.x, self.y))
        self.sigma = math.sqrt(sres / dof)

    def _calcular_intervalo(self):
        """
        t_val = busquedaInversaT(p = (1-nivel)/2, dof = n-2)
                Para 70%: p = 0.35
        rango = t_val · σ · sqrt(1 + 1/n + (xk - x_avg)² / Σ(xi-x_avg)²)
        UPI   = yk + rango
        LPI   = yk - rango
        """
        dof    = self.n - 2
        p_inv  = (1.0 - self.nivel) / 2.0   
        p_busqueda = 0.5 - p_inv    
       
        busq = busquedaInversaT(p=p_busqueda, dof=dof, error=self.E)
        busq.calcularOperaciones()
        t_val = busq.x

        xbar  = self._media(self.x)
        sx2   = sum((xi - xbar) ** 2 for xi in self.x)
        raiz  = math.sqrt(1.0 + 1.0 / self.n + (self.xk - xbar) ** 2 / sx2)

        self.rango  = t_val * self.sigma * raiz
        self.UPI_70 = self.yk + self.rango
        self.LPI_70 = self.yk - self.rango

    def calcularOperaciones(self):
        """Ejecuta todos los pasos en orden y rellena los atributos resultado."""
        self._calcular_correlacion()
        self._calcular_tail_area()
        self._calcular_regresion()
        self._calcular_yk()
        self._calcular_sigma()
        self._calcular_intervalo()


if __name__ == "__main__":
    x_data = [130, 650, 99, 150, 128, 302, 95, 945, 368, 961,
              279, 399, 1002, 1003, 534]
    y_data = [186, 699, 132, 272, 291, 331, 199, 1890, 788, 1601,
              471, 628, 1918, 1958, 1016]
    xk     = 386

    modelo = regresionLineal(x_data, y_data, xk)
    modelo.calcularOperaciones()

    print(f"r_xy       = {modelo.r_xy:.9f}  (esperado: 0.954496574)")
    print(f"r²         = {modelo.r2:.8f}  (esperado: 0.91106371)")
    print(f"tail_area  = {modelo.tail_area:.8e}  (esperado: 1.77517E-05)")
    print(f"β₀         = {modelo.beta0:.8f}  (esperado: -22.55253275)")
    print(f"β₁         = {modelo.beta1:.9f}  (esperado: 1.727932426)")
    print(f"yk         = {modelo.yk:.7f}  (esperado: 644.4293838)")
    print(f"Range      = {modelo.rango:.7f}  (esperado: 230.0017197)")
    print(f"UPI (70%)  = {modelo.UPI_70:.7f}  (esperado: 874.4311035)")
    print(f"LPI (70%)  = {modelo.LPI_70:.6f}  (esperado: 414.427664)")
