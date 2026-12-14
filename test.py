from app import diagnose
cases = [
 ("Dead battery", ["NoStart","DimLights"],90,11.4, ["WeakBattery"], False),
 ("Changed: good lights and voltage", ["NoStart"],90,12.6, [], False),
 ("Overheating", ["LowCoolant"],115,12.6, ["Overheating"], True),
 ("Changed: temp 90", ["LowCoolant"],90,12.6, [], False),
 ("Two faults", ["BrakeSqueal","Vibration"],90,12.6, ["WheelImbalance","WornBrakePads"], False),
 ("Soft brakes", ["SoftBrakePedal"],90,12.6, ["BrakeFailureRisk"], True),
 ("Low tyre", [],90,12.6, ["LowTyrePressure"], False, 22),
 ("Changed: tyre 32", [],90,12.6, [], False, 32),
 ("Air filter", ["LowPower","HighFuelUse"],90,12.6, ["CloggedAirFilter"], False),
]
print("| Case | Input | Expected | Actual | Pass |\n|---|---|---|---|---|")
for n,s,t,v,exp,u,*p in cases:
    f,_,un = diagnose(s,t,v,*p)
    print(f"| {n} | {s}, {t}C, {v}V, tyre {p[0] if p else 32} | {exp}, unsafe={u} | {f}, unsafe={un} | {(f,un)==(exp,u)} |")
