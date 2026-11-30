def validate_ingredients(ingredients: str) -> str:
    from .light_spellbook import light_spell_allowed_ingredients

    allowed: list[str] = light_spell_allowed_ingredients()
    lowered = ingredients.lower()
    for item in allowed:
        if item.lower() in lowered:
            return f"{ingredients} - VALID"
    return f"{ingredients} - INVALID"
