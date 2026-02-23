"""
Tests unitarios para la aplicación Calculadora
Usando pytest como framework de testing
"""

import pytest
from app import Calculadora


class TestCalculadora:
    """Suite de tests para la clase Calculadora"""
    
    def setup_method(self):
        """Configuración antes de cada test"""
        self.calc = Calculadora()
    
    def test_sumar_positivos(self):
        """Test suma de números positivos"""
        assert self.calc.sumar(5, 3) == 8
        assert self.calc.sumar(10, 20) == 30
    
    def test_sumar_negativos(self):
        """Test suma con números negativos"""
        assert self.calc.sumar(-5, -3) == -8
        assert self.calc.sumar(-10, 5) == -5
    
    def test_restar(self):
        """Test resta de números"""
        assert self.calc.restar(10, 5) == 5
        assert self.calc.restar(3, 8) == -5
    
    def test_multiplicar(self):
        """Test multiplicación"""
        assert self.calc.multiplicar(5, 3) == 15
        assert self.calc.multiplicar(-2, 4) == -8
        assert self.calc.multiplicar(0, 100) == 0
    
    def test_dividir(self):
        """Test división"""
        assert self.calc.dividir(10, 2) == 5
        assert self.calc.dividir(9, 3) == 3
        assert self.calc.dividir(7, 2) == 3.5
    
    def test_dividir_por_cero(self):
        """Test división por cero debe lanzar excepción"""
        with pytest.raises(ValueError, match="No se puede dividir por cero"):
            self.calc.dividir(10, 0)
    
    def test_potencia(self):
        """Test potencia"""
        assert self.calc.potencia(2, 3) == 8
        assert self.calc.potencia(5, 2) == 25
        assert self.calc.potencia(10, 0) == 1
    
    def test_operaciones_decimales(self):
        """Test con números decimales"""
        assert self.calc.sumar(1.5, 2.3) == pytest.approx(3.8)
        assert self.calc.multiplicar(2.5, 4) == 10.0
    
    def test_raiz_cuadrada(self):
        """Test raíz cuadrada"""
        assert self.calc.raiz_cuadrada(16) == 4
        assert self.calc.raiz_cuadrada(25) == 5
        assert self.calc.raiz_cuadrada(0) == 0
    
    def test_raiz_cuadrada_negativo(self):
        """Test raíz cuadrada de número negativo"""
        with pytest.raises(ValueError, match="No se puede calcular la raíz cuadrada"):
            self.calc.raiz_cuadrada(-4)
    
    def test_porcentaje(self):
        """Test cálculo de porcentaje"""
        assert self.calc.porcentaje(100, 10) == 10
        assert self.calc.porcentaje(500, 20) == 100
        assert self.calc.porcentaje(200, 50) == 100


# Tests de integración
class TestIntegracion:
    """Tests de integración para operaciones complejas"""
    
    def setup_method(self):
        self.calc = Calculadora()
    
    def test_operaciones_combinadas(self):
        """Test de múltiples operaciones"""
        resultado = self.calc.sumar(
            self.calc.multiplicar(5, 2),
            self.calc.restar(10, 3)
        )
        assert resultado == 17
    
    def test_formula_compleja(self):
        """Test fórmula: (10 + 5) * 2 / 3"""
        suma = self.calc.sumar(10, 5)
        mult = self.calc.multiplicar(suma, 2)
        resultado = self.calc.dividir(mult, 3)
        assert resultado == 10.0
