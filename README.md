Solar Simulator (Raspberry Pi Pico) — README

Overview

This project controls a mechanical shutter using a continuous-rotation servo to simulate solar illumination cycles for experiments such as:
	•	Photoelectrochemical (PEC) testing
	•	Light/dark cycling of solar materials
	•	Time-controlled illumination studies

Key features:
	•	Dark-first and Light-first cycles
	•	Tri-state logical shutter tracking (None, False, True)
	•	Deterministic final shutter position
	•	State-aware safety close (avoids unnecessary servo motion)

Hardware Requirements
Component
Details
Raspberry Pi Pico
Any standard Pico or Pico W
Continuous-rotation servo
e.g., SG90 CR
Servo power supply
5–6 V external recommended
Mechanical shutter assembly
Mounted to the servo
Wiring
Common ground between Pico and servo supply
Servo Wire
Connection
Signal
GP1
VCC
External 5–6 V
GND
Pico GND
Shutter Logical State:
	•	None = Unknown / startup
	•	False = Closed (dark)
	•	True = Open (light)

At the start of each cycle:
	•	Dark-first cycle → logical start = False (shutter closed)
	•	Light-first cycle → logical start = True (shutter open)
