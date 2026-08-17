from dfa import HealthDFA
from classifier import classify_reading
from patterns import detect_patterns


dfa = HealthDFA()

input_string = "NHH"
final_state, history, accepted = dfa.process_string(input_string)

print("Input String:", input_string)

print("State History:")

for state in history:
    print("→", state)

print("\nFinal State:", final_state)

print("Accepted:", accepted)

heart_rate = 120
temperature = 38.5

symbol = classify_reading(heart_rate, temperature)

print("Heart Rate:", heart_rate)
print("Temperature:", temperature)
print("Health Symbol:", symbol)

detected = detect_patterns(input_string)

print("\nDangerous Patterns:")

if detected:

    for item in detected:
        print(
            item["pattern"],
            "-",
            item["description"]
        )

else:
    print("No dangerous pattern detected.")