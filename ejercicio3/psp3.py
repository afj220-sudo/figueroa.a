from ejercicio2.psp2 import integracionSimpson


class busquedaInversaT(integracionSimpson):
    """
    PSP 3 — Búsqueda Inversa de x.
    HEREDA de integracionSimpson (ejercicio2.psp2).
    Reutiliza funcionT, calcularIntegral y calcularOperaciones del padre
    para integrar de 0 a x_trial en cada iteración.

    Encuentra x tal que  ∫₀ˣ f(t, dof) dt = p
    """

    def __init__(self, p: float, dof: float):
        super().__init__(x=1.0, dof=dof)   
        self.p_objetivo = float(p)
        self.resultado_x = 0.0
        self.x = 0.0                       

    def _integrar_hasta(self, limite: float) -> float:
        """
        Asigna el límite heredado self.x y llama calcularOperaciones() del padre
        para obtener la integral de 0 a limite. Devuelve self.p (del padre).
        """
        self.x = float(limite)
        super().calcularOperaciones()     
        return self.p

    def calcularOperaciones(self):
        """
        Algoritmo de búsqueda de paso con signo.
        Usa _integrar_hasta() que llama la integración heredada de psp2.
        """
        x_trial = 1.0
        d       = 0.5

        p_calc       = self._integrar_hasta(x_trial)
        error        = p_calc - self.p_objetivo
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

            p_calc = self._integrar_hasta(x_trial)
            error  = p_calc - self.p_objetivo

        self.resultado_x = x_trial
        self.x = x_trial
