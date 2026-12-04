from core.battery import battery_id_voltage
import math

def analyze_id(supply, pullup, resistance, measured, tolerance=0.05):
    expected = battery_id_voltage(supply, pullup, resistance)
    if not math.isfinite(measured) or measured < 0 or tolerance <= 0:
        raise ValueError('Invalid measurement')
    delta = measured - expected
    inferred = pullup * measured / (supply-measured) if 0 <= measured < supply else None
    return {'expected':expected,'delta':delta,'inferred_kohm':inferred,'status':'within_tolerance' if abs(delta)<=tolerance else 'investigate_low' if delta<0 else 'investigate_high'}
