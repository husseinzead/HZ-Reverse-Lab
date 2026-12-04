import math
import statistics

def fit_source(samples):
    """Least squares fit V = Voc - I*Rs, with I in amperes."""
    if len(samples)<3 or any(not math.isfinite(x) for pair in samples for x in pair):
        raise ValueError("At least three finite samples required")
    i,v=zip(*samples)
    im,vm=statistics.mean(i),statistics.mean(v)
    den=sum((x-im)**2 for x in i)
    if den<=0: raise ValueError("Vary current")
    slope=sum((x-im)*(y-vm) for x,y in samples)/den
    voc=vm-slope*im
    rmse=math.sqrt(statistics.mean((y-voc-slope*x)**2 for x,y in samples))
    return voc,-slope,rmse

def compare_boards(rows):
    results=[]
    for rail,phase,reference,measured,tolerance in rows:
        if not all(math.isfinite(x) for x in (reference,measured,tolerance)) or tolerance<0:
            raise ValueError("Invalid readings")
        delta=measured-reference
        results.append(dict(rail=rail,phase=phase,reference=reference,measured=measured,delta=delta,status="within tolerance" if abs(delta)<=tolerance else "investigate"))
    return results
