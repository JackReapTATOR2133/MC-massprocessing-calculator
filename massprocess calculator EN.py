
import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("Production Calculator")
root.geometry("850x650")
root["bg"] = "#00405f"

BG = "#00405f"
FG = "white"

# ==============================
# TOP MENU
# ==============================

tk.Label(
    root,
    text="Calculator mode:",
    bg=BG,
    fg=FG,
    font=("Arial", 11)
).pack(pady=(10, 3))

menu = ttk.Combobox(
    root,
    values=[
        "Recipe Time Calculator",
        "Production Calculator"
    ],
    state="readonly",
    width=30
)
menu.pack(pady=5)


# ==============================
# CALCULATOR FRAMES
# ==============================

frame1 = tk.Frame(root, bg=BG)
frame2 = tk.Frame(root, bg=BG)


def switch_calculator(event=None):
    frame1.pack_forget()
    frame2.pack_forget()

    if menu.get() == "Recipe Time Calculator":
        frame1.pack(fill="both", expand=True)

    elif menu.get() == "Production Calculator":
        frame2.pack(fill="both", expand=True)


menu.bind("<<ComboboxSelected>>", switch_calculator)


# ==============================
# TIME FORMAT
# ==============================

def format_time(seconds):
    seconds = int(seconds)

    hours = seconds // 3600
    minutes = (seconds % 3600) // 60
    secs = seconds % 60

    result1 = str(seconds) + " s"

    result2 = (
        str(seconds // 60) + "min "
        + str(seconds % 60) + " s"
    )

    result3 = (
        str(hours) + "h "
        + str(minutes) + "min "
        + str(secs) + " s"
    )

    return result1, result2, result3


# ==============================
# CALCULATOR 1
# ORIGINAL CALCULATOR
# ==============================

entries1 = []

labels1 = [
    "Time per unit (seconds):",
    "Parallel machines:",
    "Total material quantity:"
]

for i in range(3):
    label = tk.Label(
        frame1,
        text=labels1[i],
        bg=BG,
        fg=FG
    )
    label.place(x=75, y=30 + i * 40)

    entry = tk.Entry(frame1, width=25)
    entry.place(x=275, y=30 + i * 40)

    entries1.append(entry)


tk.Label(
    frame1,
    text="Expected production time:",
    bg=BG,
    fg=FG
).place(x=75, y=150)


result1_label = tk.Label(
    frame1,
    text="",
    bg=BG,
    fg=FG,
    justify="left",
    font=("Arial", 11)
)
result1_label.place(x=275, y=150)


def calc_main1():
    try:
        a = float(entries1[0].get())
        b = float(entries1[1].get())
        c = float(entries1[2].get())

        if a < 0 or b <= 0 or c < 0:
            raise ValueError

        maincc = c / b * a

        results = format_time(maincc)

        result1_label.config(
            text="\n".join(results)
        )

    except ValueError:
        result1_label.config(
            text="Invalid input! Check your values."
        )


calculate1 = tk.Button(
    frame1,
    text="Calculate",
    command=calc_main1,
    width=15
)
calculate1.place(x=150, y=180)


# ==============================
# CALCULATOR 2
# PRODUCTION CALCULATOR
# ==============================

main_entries = []

main_labels = [
    "Final product quantity:",
    "Time per unit (seconds):",
    "Parallel machines:"
]

for i in range(3):
    label = tk.Label(
        frame2,
        text=main_labels[i],
        bg=BG,
        fg=FG
    )
    label.place(x=30, y=30 + i * 40)

    entry = tk.Entry(frame2, width=20)
    entry.place(x=230, y=30 + i * 40)

    main_entries.append(entry)


# MATERIAL INPUTS

tk.Label(
    frame2,
    text="Materials:",
    bg=BG,
    fg=FG,
    font=("Arial", 12, "bold")
).place(x=30, y=165)

tk.Label(
    frame2,
    text="Material name",
    bg=BG,
    fg=FG
).place(x=30, y=195)

tk.Label(
    frame2,
    text="Amount per unit",
    bg=BG,
    fg=FG
).place(x=230, y=195)


material_entries = []

for i in range(6):

    name_entry = tk.Entry(frame2, width=25)
    name_entry.place(x=30, y=225 + i * 35)

    amount_entry = tk.Entry(frame2, width=20)
    amount_entry.place(x=230, y=225 + i * 35)

    material_entries.append(
        (name_entry, amount_entry)
    )


# PRODUCTION RESULTS

time_result = tk.Label(
    frame2,
    text="Production time:",
    bg=BG,
    fg=FG,
    justify="left",
    font=("Arial", 11)
)
time_result.place(x=480, y=30)


materials_result = tk.Label(
    frame2,
    text="Material consumption:",
    bg=BG,
    fg=FG,
    justify="left",
    font=("Arial", 11)
)
materials_result.place(x=480, y=190)


# PRODUCTION CALCULATION

def calc_main2():
    try:
        quantity = float(main_entries[0].get())
        time_per_unit = float(main_entries[1].get())
        parallels = int(main_entries[2].get())

        if quantity < 0 or time_per_unit < 0 or parallels <= 0:
            raise ValueError

        total_time = quantity * time_per_unit / parallels

        results = format_time(total_time)

        time_result.config(
            text="Total production time:\n\n"
            + "\n".join(results)
        )

        material_result = "Total material consumption:\n"

        for name_entry, amount_entry in material_entries:

            name = name_entry.get().strip()
            amount_text = amount_entry.get().strip()

            if not name and not amount_text:
                continue

            if not name or not amount_text:
                raise ValueError

            amount = float(amount_text)

            if amount < 0:
                raise ValueError

            total_amount = amount * quantity

            material_result += (
                "\n" + name + ": "
                + str(total_amount)
            )

        materials_result.config(
            text=material_result
        )

    except ValueError:
        time_result.config(
            text="Invalid input! Check your values."
        )
        materials_result.config(text="")


calculate2 = tk.Button(
    frame2,
    text="Calculate",
    command=calc_main2,
    width=15
)
calculate2.place(x=500, y=145)


# ==============================
# START
# ==============================

menu.current(0)
switch_calculator()

root.mainloop()
