def calcular_estadisticas_notas(notas):
    # Esta función calcula estadísticas de notas
    """
    Calcula estadísticas básicas sobre una lista de calificaciones numéricas.
    """
    # --- ESCRIBE TU CÓDIGO AQUÍ ---
    if not notas:
        return {
            "total": 0,
            "promedio": 0.0,
            "aprobados": 0,
            "reprobados": 0,
            "nota_maxima": 0.0,
            "nota_minima": 0.0
        }
    
    total = len(notas)
    promedio = round(sum(notas) / total, 2)
    aprobados = sum(1 for n in notas if n >= 3.0)
    reprobados = sum(1 for n in notas if n < 3.0)
    
    return {
        "total": total,
        "promedio": promedio,
        "aprobados": aprobados,
        "reprobados": reprobados,
        "nota_maxima": max(notas),
        "nota_minima": min(notas)
    }