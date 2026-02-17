"""
Aplicación de ejemplo para CI/CD Pipeline
Calculadora simple con funciones básicas
"""

class Calculadora:
    """Clase calculadora con operaciones básicas"""
    
    def sumar(self, a, b):
        """Suma dos números"""
        return a + b
    
    def restar(self, a, b):
        """Resta dos números"""
        return a - b
    
    def multiplicar(self, a, b):
        """Multiplica dos números"""
        return a * b
    
    def dividir(self, a, b):
        """Divide dos números"""
        if b == 0:
            raise ValueError("No se puede dividir por cero")
        return a / b
    
    def potencia(self, base, exponente):
        """Calcula la potencia de un número"""
        return base ** exponente


def main():
    """Función principal de la aplicación"""
    calc = Calculadora()
    
    print("=== Calculadora CI/CD Demo ===")
    print(f"5 + 3 = {calc.sumar(5, 3)}")
    print(f"10 - 4 = {calc.restar(10, 4)}")
    print(f"6 * 7 = {calc.multiplicar(6, 7)}")
    print(f"20 / 5 = {calc.dividir(20, 5)}")
    print(f"2 ^ 8 = {calc.potencia(2, 8)}")
    print("¡Aplicación ejecutada exitosamente!")


if __name__ == "__main__":
    main()
