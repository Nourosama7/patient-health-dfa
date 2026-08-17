dangerous_patterns = {
    "HHC": "Repeated high readings followed by critical condition",
    "CC": "Two consecutive critical readings",
    "HHH": "Persistent high readings"
}


def detect_patterns(input_string):

    detected = []

    for pattern, description in dangerous_patterns.items():

        if pattern in input_string:

            detected.append({
                "pattern": pattern,
                "description": description
            })

    return detected