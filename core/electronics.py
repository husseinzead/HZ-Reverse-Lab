import math

def divider(v, upper, lower):
    if not all(math.isfinite(x) for x in (v,upper,lower)) or v<0 or upper<=0 or lower<0:
        raise ValueError("Invalid parameters")
    return v*lower/(upper+lower)

def ntc_resistance(temp_c, r25, beta):
    if temp_c<=-273.15 or r25<=0 or beta<=0:
        raise ValueError("Invalid NTC parameters")
    return r25*math.exp(beta*(1/(temp_c+273.15)-1/298.15))

def ntc_temperature(resistance,r25,beta):
    if min(resistance,r25,beta)<=0:
        raise ValueError("Invalid NTC parameters")
    inv=1/298.15+math.log(resistance/r25)/beta
    if inv<=0:
        raise ValueError("Outside model")
    return 1/inv-273.15

def load_model(voltage,resistance):
    if voltage<0 or resistance<=0:
        raise ValueError("Invalid load")
    return voltage/resistance,voltage**2/resistance

def charging_path(vin,vout,current):
    if min(vin,vout,current)<0 or current==0:
        raise ValueError("Positive current required")
    return (vin-vout)/current,(vin-vout)*current

def parallel_resistance(values):
    if not values or any(x<=0 for x in values):
        raise ValueError("Positive resistances required")
    return 1/sum(1/x for x in values)
