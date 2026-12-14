"""Run: python app.py  (loads the OWL file, opens a window, calls HermiT)"""
from owlready2 import *

onto = get_ontology("cardoctor.owl").load()

def diagnose(symptoms, temp, volt, tyre=32):
    world = World()
    o = world.get_ontology("cardoctor.owl").load()
    with o:
        car = o.Car("UserCar", hasSymptom=[o[x] for x in symptoms],
                    engineTemp=temp, batteryVoltage=volt, tyrePressure=tyre)
        sync_reasoner(world, debug=0)
    types_ = [c for c in o.Fault.subclasses() if isinstance(car, c)]
    shops = sorted({v.name for c in types_ + ([o.UnsafeToDrive] if isinstance(car, o.UnsafeToDrive) else []) for r in c.is_a
                    if isinstance(r, Restriction) and r.property == o.needsVisit
                    for v in [r.value]})
    return sorted(c.name for c in types_), shops, isinstance(car, o.UnsafeToDrive)

WHY = {"WeakBattery":"NoStart + (DimLights or voltage < 12)",
 "Overheating":"LowCoolant + temperature > 105", "WornBrakePads":"BrakeSqueal",
 "BrakeFailureRisk":"SoftBrakePedal", "OilProblem":"OilLightOn",
 "WheelImbalance":"Vibration", "AlternatorFault":"BatteryLightOn",
 "CloggedAirFilter":"LowPower + HighFuelUse", "WornSparkPlugs":"Misfire",
 "LowTyrePressure":"tyre pressure < 28", "ACProblem":"WeakAC"}

if __name__ == "__main__":
    import tkinter as tk
    root = tk.Tk(); root.title("Smart Car Diagnosis")
    checks = {}
    for i, n in enumerate(sorted(x.name for x in onto.Symptom.instances())):
        checks[n] = tk.BooleanVar()
        tk.Checkbutton(root, text=n, variable=checks[n]).grid(row=i//2, column=i%2, sticky="w")
    entries = []
    for i, (label, value) in enumerate([("Engine temp (C)",90),("Battery (V)",12.6),("Tyre (PSI)",32)]):
        tk.Label(root, text=label).grid(row=7+i, column=0, sticky="w")
        e = tk.Entry(root); e.insert(0, value); e.grid(row=7+i, column=1); entries.append(e)
    out = tk.Label(root, justify="left", wraplength=420)
    out.grid(row=11, column=0, columnspan=2, pady=8)
    def run():
        try:
            temp, volt, tyre = int(entries[0].get()), float(entries[1].get()), int(entries[2].get())
        except ValueError:
            out.config(text="Enter valid numbers."); return
        f, shops, unsafe = diagnose([n for n,v in checks.items() if v.get()], temp, volt, tyre)
        lines = [f"{x}  (because: {WHY[x]})" for x in f] or ["No fault inferred"]
        if shops: lines.append("Visit: " + ", ".join(shops))
        if unsafe: lines.append("DO NOT DRIVE!")
        out.config(text="\n".join(lines), fg="red" if unsafe else "black")
    tk.Button(root, text="Diagnose", command=run).grid(row=10, column=0, columnspan=2)
    root.mainloop()
