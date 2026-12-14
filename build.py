from owlready2 import *
onto = get_ontology("http://example.org/cardoctor.owl")
with onto:
    class Car(Thing): pass
    class Symptom(Thing): pass
    class Workshop(Thing): pass
    class Fault(Car): pass
    class UnsafeToDrive(Car): pass
    class hasSymptom(Car >> Symptom): pass
    class needsVisit(Car >> Workshop): pass
    class engineTemp(Car >> int, FunctionalProperty): pass
    class batteryVoltage(Car >> float, FunctionalProperty): pass
    class tyrePressure(Car >> int, FunctionalProperty): pass

    s = {n: Symptom(n) for n in ["NoStart","DimLights","LowCoolant","BrakeSqueal",
                                  "SoftBrakePedal","OilLightOn","Vibration",
                                  "BatteryLightOn","LowPower","HighFuelUse","Misfire","WeakAC"]}
    w = {n: Workshop(n) for n in ["Electrical","Cooling","Brakes","Engine","Tyres","AirCondition","Towing"]}
    has = lambda n: hasSymptom.value(s[n])

    def fault(name, rule, shop, unsafe=False):
        c = types.new_class(name, (Fault,))
        c.equivalent_to = [Car & rule]
        c.is_a.append(needsVisit.value(w[shop]))
        if unsafe: c.is_a.append(UnsafeToDrive)

    fault("WeakBattery", has("NoStart") & (has("DimLights") |
          batteryVoltage.some(ConstrainedDatatype(float, max_exclusive=12.0))), "Electrical")
    fault("Overheating", has("LowCoolant") &
          engineTemp.some(ConstrainedDatatype(int, min_exclusive=105)), "Cooling", True)
    fault("WornBrakePads", has("BrakeSqueal"), "Brakes")
    fault("BrakeFailureRisk", has("SoftBrakePedal"), "Brakes", True)
    fault("OilProblem", has("OilLightOn"), "Engine", True)
    fault("WheelImbalance", has("Vibration"), "Tyres")

    fault("AlternatorFault", has("BatteryLightOn"), "Electrical")
    fault("CloggedAirFilter", has("LowPower") & has("HighFuelUse"), "Engine")
    fault("WornSparkPlugs", has("Misfire"), "Engine")
    fault("LowTyrePressure", tyrePressure.some(ConstrainedDatatype(int, max_exclusive=28)), "Tyres")
    fault("ACProblem", has("WeakAC"), "AirCondition")
    UnsafeToDrive.is_a.append(needsVisit.value(w["Towing"]))

    def car(name, syms, temp, volt, tyre=32):
        Car(name, hasSymptom=[s[x] for x in syms], engineTemp=temp, batteryVoltage=volt, tyrePressure=tyre)
    car("AhmedCar", ["NoStart","DimLights"], 90, 11.4)
    car("SaraCar", ["LowCoolant"], 115, 12.6)
    car("OmarCar", ["BrakeSqueal","Vibration"], 90, 12.6)
    car("MonaCar", [], 90, 12.6)
    car("AliCar", ["LowPower","HighFuelUse"], 90, 12.6, 22)
onto.save("cardoctor.owl")
