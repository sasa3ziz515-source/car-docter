# Smart Car Diagnosis (CF321 Project 2)
An OWL expert system that infers car faults, the workshop needed, and whether the car is unsafe to drive.
**User:** a driver. **Data:** fictional.

## Ontology
- Classes: Car (Fault subclasses, UnsafeToDrive), Symptom, Workshop
- Object properties: hasSymptom, needsVisit
- Data properties: engineTemp, batteryVoltage, tyrePressure

| Inferred class | Rule | Workshop | Unsafe |
|---|---|---|---|
| WeakBattery | NoStart AND (DimLights OR voltage < 12) | Electrical | No |
| Overheating | LowCoolant AND temp > 105 | Cooling | Yes |
| WornBrakePads | BrakeSqueal | Brakes | No |
| BrakeFailureRisk | SoftBrakePedal | Brakes | Yes |
| OilProblem | OilLightOn | Engine | Yes |
| WheelImbalance | Vibration | Tyres | No |
| AlternatorFault | BatteryLightOn | Electrical | No |
| CloggedAirFilter | LowPower AND HighFuelUse | Engine | No |
| WornSparkPlugs | Misfire | Engine | No |
| LowTyrePressure | tyre pressure < 28 | Tyres | No |
| ACProblem | WeakAC | AirCondition | No |

Every UnsafeToDrive car also needs Towing (chained inference).

## Run in Protege
Open `cardoctor.owl`, then Reasoner > HermiT > Start reasoner.

## DL Queries (tick "Instances")
| Query | Answers | Expected |
|---|---|---|
| WeakBattery | Which cars have a weak battery? | AhmedCar |
| UnsafeToDrive | Which cars must not move? | SaraCar |
| needsVisit value Brakes | Who needs the brake workshop? | OmarCar |
| LowTyrePressure | Who has low tyres? | AliCar |
| needsVisit value Towing | Who needs a tow? | SaraCar |

## Demo: change a fact
On SaraCar change engineTemp from 115 to 90, then Reasoner > Synchronize. She is no longer Overheating or UnsafeToDrive.
MonaCar has no symptoms, so nothing is inferred (open world: this does not prove she is healthy).

## App (bonus)
Needs Python and Java: `pip install owlready2`, then `python app.py`. It calls HermiT directly.
`python test.py` runs the tests. `python build.py` regenerates the OWL file.

## Test results
| Case | Input | Expected | Actual | Pass |
|---|---|---|---|---|
| Dead battery | ['NoStart', 'DimLights'], 90C, 11.4V, tyre 32 | ['WeakBattery'], unsafe=False | ['WeakBattery'], unsafe=False | True |
| Changed: good lights and voltage | ['NoStart'], 90C, 12.6V, tyre 32 | [], unsafe=False | [], unsafe=False | True |
| Overheating | ['LowCoolant'], 115C, 12.6V, tyre 32 | ['Overheating'], unsafe=True | ['Overheating'], unsafe=True | True |
| Changed: temp 90 | ['LowCoolant'], 90C, 12.6V, tyre 32 | [], unsafe=False | [], unsafe=False | True |
| Two faults | ['BrakeSqueal', 'Vibration'], 90C, 12.6V, tyre 32 | ['WheelImbalance', 'WornBrakePads'], unsafe=False | ['WheelImbalance', 'WornBrakePads'], unsafe=False | True |
| Soft brakes | ['SoftBrakePedal'], 90C, 12.6V, tyre 32 | ['BrakeFailureRisk'], unsafe=True | ['BrakeFailureRisk'], unsafe=True | True |
| Low tyre | [], 90C, 12.6V, tyre 22 | ['LowTyrePressure'], unsafe=False | ['LowTyrePressure'], unsafe=False | True |
| Changed: tyre 32 | [], 90C, 12.6V, tyre 32 | [], unsafe=False | [], unsafe=False | True |
| Air filter | ['LowPower', 'HighFuelUse'], 90C, 12.6V, tyre 32 | ['CloggedAirFilter'], unsafe=False | ['CloggedAirFilter'], unsafe=False | True |
