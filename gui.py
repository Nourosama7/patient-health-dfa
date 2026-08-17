import tkinter as tk
from tkinter import messagebox

from classifier import classify_reading
from dfa import HealthDFA
from patterns import detect_patterns




dfa = HealthDFA()

health_history = ""




def draw_dfa(current_state="Stable"):

    dfa_canvas.delete("all")

  
    positions = {
        "Stable": (80, 90),
        "Warning": (240, 90),
        "Critical": (400, 90),
        "Emergency": (560, 90)
    }

    

    dfa_canvas.create_line(
        120, 90,
        200, 90,
        arrow=tk.LAST,
        width=2
    )

    dfa_canvas.create_line(
        280, 90,
        360, 90,
        arrow=tk.LAST,
        width=2
    )

    dfa_canvas.create_line(
        440, 90,
        520, 90,
        arrow=tk.LAST,
        width=2
    )

  

    dfa_canvas.create_text(
        160,
        70,
        text="H",
        font=("Arial", 12, "bold")
    )

    dfa_canvas.create_text(
        320,
        70,
        text="H",
        font=("Arial", 12, "bold")
    )

    dfa_canvas.create_text(
        480,
        70,
        text="C",
        font=("Arial", 12, "bold")
    )

    

    for state, (x, y) in positions.items():

        radius = 35

        dfa_canvas.create_oval(
            x - radius,
            y - radius,
            x + radius,
            y + radius,
            outline="black",
            width=3
        )

        dfa_canvas.create_text(
            x,
            y,
            text=state,
            font=("Arial", 10, "bold")
        )

   

    x, y = positions[current_state]

    dfa_canvas.create_oval(
        x - 40,
        y - 40,
        x + 40,
        y + 40,
        outline="red",
        width=4
    )




def analyze_reading():

    global health_history

    try:

        heart_rate = float(
            heart_rate_entry.get()
        )

        temperature = float(
            temperature_entry.get()
        )

    except ValueError:

        messagebox.showerror(
            "Invalid Input",
            "Please enter valid numbers."
        )

        return

  

    symbol = classify_reading(
        heart_rate,
        temperature
    )

    

    health_history += symbol

    

    final_state, state_history, accepted = \
        dfa.process_string(health_history)

   

    detected_patterns = detect_patterns(
        health_history
    )

    

    draw_dfa(final_state)

    
  

    symbol_label.config(
        text=f"Current Symbol: {symbol}"
    )

    

    state_label.config(
        text=f"Current State: {final_state}"
    )

    

    formatted_history = " → ".join(
        health_history
    )

    history_label.config(
        text=f"Health History: {formatted_history}"
    )

    

    if accepted:

        alert_label.config(
            text="🚨 EMERGENCY DETECTED"
        )

    elif final_state == "Critical":

        alert_label.config(
            text="⚠️ CRITICAL CONDITION"
        )

    elif final_state == "Warning":

        alert_label.config(
            text="⚠️ WARNING"
        )

    else:

        alert_label.config(
            text="✅ Patient is Stable"
        )

   

    if detected_patterns:

        pattern_text = "Dangerous Pattern(s):\n"

        for item in detected_patterns:

            pattern_text += (
                f"{item['pattern']} - "
                f"{item['description']}\n"
            )

        pattern_label.config(
            text=pattern_text
        )

    else:

        pattern_label.config(
            text="Dangerous Pattern: None"
        )




def reset_system():

    global health_history

    health_history = ""

    dfa.current_state = dfa.start_state

   

    heart_rate_entry.delete(
        0,
        tk.END
    )

    temperature_entry.delete(
        0,
        tk.END
    )



    symbol_label.config(
        text="Current Symbol: --"
    )

    state_label.config(
        text="Current State: Stable"
    )

    history_label.config(
        text="Health History: --"
    )

    alert_label.config(
        text="Status: Waiting for reading..."
    )

    pattern_label.config(
        text="Dangerous Pattern: None"
    )



    draw_dfa("Stable")




root = tk.Tk()

root.title(
    "Patient Health State Monitoring"
)

root.geometry(
    "700x850"
)

root.resizable(
    False,
    False
)




title = tk.Label(
    root,
    text="Patient Health State Monitoring",
    font=("Arial", 22, "bold")
)

title.pack(
    pady=20
)



input_frame = tk.Frame(root)

input_frame.pack(
    pady=5
)




heart_rate_label = tk.Label(
    input_frame,
    text="Heart Rate:",
    font=("Arial", 13)
)

heart_rate_label.grid(
    row=0,
    column=0,
    padx=10,
    pady=8
)


heart_rate_entry = tk.Entry(
    input_frame,
    width=20,
    font=("Arial", 13)
)

heart_rate_entry.grid(
    row=0,
    column=1,
    padx=10,
    pady=8
)




temperature_label = tk.Label(
    input_frame,
    text="Temperature:",
    font=("Arial", 13)
)

temperature_label.grid(
    row=1,
    column=0,
    padx=10,
    pady=8
)


temperature_entry = tk.Entry(
    input_frame,
    width=20,
    font=("Arial", 13)
)

temperature_entry.grid(
    row=1,
    column=1,
    padx=10,
    pady=8
)




analyze_button = tk.Button(
    root,
    text="Analyze Reading",
    font=("Arial", 13, "bold"),
    command=analyze_reading,
    width=20
)

analyze_button.pack(
    pady=12
)




symbol_label = tk.Label(
    root,
    text="Current Symbol: --",
    font=("Arial", 14)
)

symbol_label.pack(
    pady=5
)


state_label = tk.Label(
    root,
    text="Current State: Stable",
    font=("Arial", 16, "bold")
)

state_label.pack(
    pady=5
)


history_label = tk.Label(
    root,
    text="Health History: --",
    font=("Arial", 14)
)

history_label.pack(
    pady=5
)


alert_label = tk.Label(
    root,
    text="Status: Waiting for reading...",
    font=("Arial", 16, "bold")
)

alert_label.pack(
    pady=8
)




pattern_label = tk.Label(
    root,
    text="Dangerous Pattern: None",
    font=("Arial", 12, "bold"),
    wraplength=600,
    justify="center"
)

pattern_label.pack(
    pady=8
)




dfa_title = tk.Label(
    root,
    text="DFA State Visualization",
    font=("Arial", 15, "bold")
)

dfa_title.pack(
    pady=5
)




dfa_canvas = tk.Canvas(
    root,
    width=650,
    height=180,
    bg="white"
)

dfa_canvas.pack(
    pady=5
)




reset_button = tk.Button(
    root,
    text="Reset",
    font=("Arial", 12),
    command=reset_system,
    width=15
)

reset_button.pack(
    pady=12
)




draw_dfa()




root.mainloop()