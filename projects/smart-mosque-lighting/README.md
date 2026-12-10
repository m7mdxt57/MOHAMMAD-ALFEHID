# Smart Mosque Lighting System

**Team project (4 members) · Umm Al-Qura University · Dec 2025**

An automatic lighting prototype for mosques: the lights turn on when someone enters and turn off by themselves after a period with no motion. The goal is to cut wasted energy and make the space more convenient.

<p align="center"><img src="images/final-prototype.png" width="90%"></p>

## How it works
1. A **PIR motion sensor** feeds a digital input on the **Arduino Uno**.
2. When motion is detected, the Arduino drives a channel of a **4-channel relay module**, which switches the light on.
3. A timer restarts on every new detection. If no motion is seen for the idle period (5 s in the demo), the relay opens and the light turns off.

<p align="center"><img src="images/arduino-circuit.png" width="90%"></p>

## Components
| Part | Role |
|---|---|
| Arduino Uno | Controller |
| PIR motion sensor | Detects people |
| 4-channel relay module | Switches the lighting load |
| LED light | Load used in the prototype |
| Limit switch (roller lever) | Extra input on the model |

## Code
[`code/smart_mosque_lighting/smart_mosque_lighting.ino`](code/smart_mosque_lighting/smart_mosque_lighting.ino)

## What I'd add next
- Prayer-time schedules that switch lighting before and after each prayer
- Occupancy zones so only the used part of the hall is lit
- Adaptive brightness based on the number of worshippers
- Emergency lighting mode during power outages

## My role
Circuit wiring, Arduino programming, and assembly of the prototype with the team.
