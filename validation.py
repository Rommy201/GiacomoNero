"""Validazione degli input numerici condivisa dall'interfaccia."""

import math


def positive_number(text):
    value = float(text.strip().replace(',', '.'))
    if not math.isfinite(value) or value <= 0:
        raise ValueError('Expected a positive finite number')
    return value


def deck_count(text):
    value = positive_number(text)
    if not value.is_integer() or not 1 <= value <= 8:
        raise ValueError('Expected an integer between 1 and 8')
    return int(value)