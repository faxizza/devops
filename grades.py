
def clean_grades(values):
    """Conserve uniquement les notes numériques entre 0 et 20."""
    return [v for v in values if isinstance(v, (int, float)) and 0 <= v <= 20]


def average(values):
    """Calcule la moyenne ou retourne None si la liste est vide."""
    if not values:
        return None
    return sum(values) / len(values)


def mention(avg):
    """Retourne la mention correspondant à la moyenne."""
    if avg is None:
        return "Aucune note"
    elif avg < 10:
        return "Insuffisant"
    elif avg < 14:
        return "Moyen"
    else:
        return "Bien"

def max_grade(values):
    """Retourne la plus grande note ou None."""
    if not values:
        return None
    return max(values)
