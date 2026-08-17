def classify_reading(heart_rate, temperature):
    
    if heart_rate >= 140 or temperature >= 40:
        return "C"

    elif heart_rate >= 120 or temperature >= 38:
        return "H"

    elif heart_rate < 50 or temperature < 36:
        return "L"

    else:
        return "N"