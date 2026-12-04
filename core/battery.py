"""Ideal resistive battery ID model; not a device-specific PMIC model."""
import math


def battery_id_voltage(supply: float, pullup_kohm: float, id_kohm: float) -> float:
    if not all(math.isfinite(x) for x in (supply, pullup_kohm, id_kohm)):
        raise ValueError('Inputs must be finite')
    if supply < 0 or pullup_kohm <= 0 or id_kohm < 0:
        raise ValueError('Invalid circuit parameters')
    return supply * id_kohm / (pullup_kohm + id_kohm)
