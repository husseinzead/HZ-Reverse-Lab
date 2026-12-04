import math

def fit_divider(samples):
    """Fit Vout = Vref * R/(R+Rp) from known Vref and resistance.
    Samples are (Vref, R_ohm, Vout). Median inferred pull-up is robust to outliers."""
    import statistics
    if len(samples)<3:
        raise ValueError("At least three samples required")
    inferred=[]
    for v,r,y in samples:
        if not all(math.isfinite(x) for x in (v,r,y)) or not (v>y>0 and r>0):
            raise ValueError("Require Vref > Vout > 0 and R > 0")
        inferred.append(r*(v/y-1))
    rp=statistics.median(inferred)
    errors=[y-v*r/(r+rp) for v,r,y in samples]
    return rp,math.sqrt(sum(e*e for e in errors)/len(errors)),errors

def uart_timing(baud,data_bits=8,parity=False,stop_bits=1):
    if baud<=0 or data_bits not in (5,6,7,8,9) or stop_bits not in (1,1.5,2):
        raise ValueError("Invalid UART settings")
    bits=1+data_bits+int(parity)+stop_bits
    return 1e6/baud, bits*1e6/baud, baud/bits

def i2c_address(address,read=False):
    if not 0<=address<=127:
        raise ValueError("Expected 7-bit address")
    return (address<<1)|int(read)
