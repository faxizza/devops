
from grades import clean_grades, average, mention, max_grade

def test_clean_grades():
    assert clean_grades([12, 15, -2, 25, "abc"]) == [12, 15]


def test_average():
    assert average([10, 14, 16]) == 40 / 3


def test_average_empty():
    assert average([]) is None


def test_mention():
    assert mention(None) == "Aucune note"
    assert mention(8) == "Insuffisant"
    assert mention(12) == "Moyen"
    assert mention(16) == "Bien"

def test_max_grade():
    assert max_grade([12, 15, 18, 9]) == 18
    assert max_grade([10, 20, 14]) == 20


def test_max_grade_empty():
    assert max_grade([]) is None