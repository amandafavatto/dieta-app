"""
Funções auxiliares e utilitários
"""
from datetime import datetime, date, timedelta

def make_dt(time_str, base_date=None):
    """Converte 'HH:MM' em datetime (associa ao base_date; se base_date None usa hoje)."""
    if base_date is None:
        base_date = date.today()
    h, m = map(int, time_str.split(':'))
    return datetime.combine(base_date, datetime.min.time()) + timedelta(hours=h, minutes=m)
