import sys
from pathlib import Path

import pytest

# Agregar la carpeta padre al path para importar calculadora
sys.path.insert(0, str(Path(__file__).parent.parent))

from calculadora import (
    calcular_propina,
    calcular_total_con_propina,
    dividir_entre_personas,
    calcular_cuenta_completa,
)


# ── Tests de calcular_propina ──────────────────────

def test_propina_15_porciento():
    assert calcular_propina(100.0, 15) == 15.0

def test_propina_10_porciento():
    assert calcular_propina(200.0, 10) == 20.0

def test_propina_cero_porciento():
    assert calcular_propina(100.0, 0) == 0.0

def test_propina_total_correcto():
    assert calcular_total_con_propina(100, 33) == 133.0

def test_propina_redondea_dos_decimales():
    assert calcular_propina(33.33, 15) == 5.0  # 4.9995 → 5.0

def test_propina_total_negativo_lanza_error():
    with pytest.raises(ValueError, match="negativo"):
        calcular_propina(-50.0, 15)

def test_propina_porcentaje_negativo_lanza_error():
    with pytest.raises(ValueError, match="negativo"):
        calcular_propina(100.0, -10)


# ── Tests de dividir_entre_personas ───────────────

def test_dividir_entre_dos():
    assert dividir_entre_personas(100.0, 2) == 50.0

def test_dividir_entre_una_persona():
    assert dividir_entre_personas(75.0, 1) == 75.0

def test_dividir_cero_personas_lanza_error():
    with pytest.raises(ValueError, match="mayor a 0"):
        dividir_entre_personas(100.0, 0)

def test_dividir_personas_negativas_lanza_error():
    with pytest.raises(ValueError, match="mayor a 0"):
        dividir_entre_personas(100.0, -3)


# ── Tests de calcular_cuenta_completa ─────────────

def test_cuenta_completa_estructura():
    resultado = calcular_cuenta_completa(100.0, 15, 2)
    assert "subtotal" in resultado
    assert "propina" in resultado
    assert "total" in resultado
    assert "por_persona" in resultado

def test_cuenta_completa_calculo_correcto():
    resultado = calcular_cuenta_completa(100.0, 15, 2)
    assert resultado["subtotal"] == 100.0
    assert resultado["propina"] == 15.0
    assert resultado["total"] == 115.0
    assert resultado["por_persona"] == 57.5

def test_cuenta_completa_cuatro_personas():
    resultado = calcular_cuenta_completa(200.0, 10, 4)
    assert resultado["total"] == 220.0
    assert resultado["por_persona"] == 55.0