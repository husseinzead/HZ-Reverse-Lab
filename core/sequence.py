def analyze_sequence(reference, observed):
    """Compare manually entered rail readings against user-defined ranges."""
    results=[]
    for rail, low, high in reference:
        value=observed.get(rail)
        status='not_measured' if value is None else 'low' if value<low else 'high' if value>high else 'within_range'
        results.append({'rail':rail,'minimum':low,'maximum':high,'measured':value,'status':status})
    return results
