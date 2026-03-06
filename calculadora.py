"""Funciones para calcular propinas y dividir cuentas."""
def calcular_propina(subtotal: float, tip_porcentaje: float) -> float:
    """Calcula el monto de la propina dado un subtotal y porcentaje."""
    if subtotal <= 0:
        raise ValueError(f"Subtotal no puede ser negativo, es {subtotal}")
    if tip_porcentaje < 0:
        raise ValueError(f"Porcentaje no puede ser negativo, recibido {tip_porcentaje}")
    return round(subtotal * (tip_porcentaje / 100), 2)

def calcular_total_con_propina(subtotal: float, propina: float) -> float:
    """Retorna la suma del subtotal más la propina."""
    return round(subtotal + propina, 2)

def dividir_entre_personas(total: float, personas: int) -> float:
    """Divide el total entre el número de personas."""
    if personas <= 0:
        raise ValueError(f"Numero de personas deber ser mayor a 0, es {personas}")
    return round(total / personas, 2)

def calcular_cuenta_completa(subtotal: float, porcentaje: float, personas: int) -> dict[str, float]:
    """Calcula el resumen completo de la cuenta con propina."""
    propina = calcular_propina(subtotal, porcentaje)
    total = calcular_total_con_propina(subtotal, propina)
    por_persona = dividir_entre_personas(total, personas)
    return {
        "subtotal": round(subtotal, 2),
        "propina": propina,
        "total": total,
        "por_persona": por_persona,
    }
