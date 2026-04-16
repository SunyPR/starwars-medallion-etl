from datetime import datetime, timezone


def transform_characters(raw_data):
    """
    Toma la raw data (lista de personajes) y devuelve una lista de personajes
    limpios con transformaciones aplicadas.

    Args:
        raw_data: Lista de dicts (cada uno es un personaje de la API).

    Returns:
        Lista de dicts limpios y enriquecidos.
    """
    if raw_data is None:
        print("[TRANSFORM] Error: No data to transform")
        return []

    if not isinstance(raw_data, list):
        print("[TRANSFORM] Error: raw_data must be a list")
        return []

    transformed_chars = []
    for raw_character in raw_data:
        cleaned = transform_character(raw_character)
        if cleaned is not None:
            transformed_chars.append(cleaned)

    print(f"[TRANSFORM] Transformed {len(transformed_chars)} characters")
    return transformed_chars


def _safe_int(value, default=None): #Función auxiliar para convertir a int valores string
    """Convierte string a int. Retorna default si no es posible (ej. 'unknown')."""
    if value is None or value == "unknown" or value == "n/a":
        return default
    try:
        # Algunos valores tienen comas: "1,358" -> 1358
        cleaned = str(value).replace(",", "").strip() #Convierte el dato entrante a string, le quita las comas y los espacios
        return int(float(cleaned)) if cleaned else default #si cleaned tiene contenido, devuelve el numero en integer, si no, devuelve None
    except (ValueError, TypeError):
        return default


def transform_character(raw_character):
    """
    Limpia y enriquece un solo personaje.

    Transformaciones:
    1. CLEAN: height y mass a int; name estandarizado (strip + title case).
    2. CALCULATED: bmi (índice de masa corporal) cuando height y mass son válidos.
    3. METADATA: processed_at (UTC), source.
    """
    if not raw_character or not isinstance(raw_character, dict):
        return None

    # 1. CLEAN — convertir height y mass a números
    height_cm = _safe_int(raw_character.get("height"))
    mass_kg = _safe_int(raw_character.get("mass"))

    # 1. CLEAN — estandarizar name (strip, title case para legibilidad)
    name_raw = raw_character.get("name") or ""
    cleaned_name = name_raw.strip().title() if name_raw else ""

    # 2. CALCULATED — BMI = mass / (height/100)² (solo si ambos son válidos)
    bmi = None
    if height_cm and mass_kg and height_cm > 0:
        height_m = height_cm / 100
        bmi = round(mass_kg / (height_m ** 2), 2)

    # 3. METADATA
    processed_at = datetime.now(timezone.utc).isoformat()
    source = "https://swapi.dev/api"

    # Construir documento limpio (solo campos relevantes + nuevos)
    cleaned = {
        "url": raw_character.get("url"),
        "name": cleaned_name,
        "height": height_cm,
        "mass": mass_kg,
        "hair_color": raw_character.get("hair_color") or "unknown",
        "skin_color": raw_character.get("skin_color") or "unknown",
        "eye_color": raw_character.get("eye_color") or "unknown",
        "birth_year": raw_character.get("birth_year") or "unknown",
        "gender": raw_character.get("gender") or "unknown",
        "bmi": bmi,
        "processed_at": processed_at,
        "source": source,
    }

    return cleaned
