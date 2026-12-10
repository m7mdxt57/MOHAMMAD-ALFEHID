# Graduation Project: Autonomous Turf Mower Robot 🚧 In progress

**B.Sc. Mechatronics Engineering capstone · Umm Al-Qura University · Team of 3 · Started Sep 2026**

> This project is in the design phase. This page is updated as the work moves forward.

An autonomous grass-cutting robot for **football fields**. It maps the pitch, plans its own coverage path, and mows with centimeter-level accuracy. A separate **docking station** handles charging and maintenance, so the robot itself only has to execute the work.

<p align="center"><img src="images/concept-drive-and-cutter.png" width="80%"></p>
<p align="center"><em>Early concept model of the robot's drive, steering, and cutter layout</em></p>

## Why this project
We compared it with an alternative idea (a pipe-inspection spider robot) across 11 criteria: budget, timeline, software, hardware, flexibility, reliability, power, patents, similar global capstones, and fit with Saudi Vision 2030. The team chose the turf mower because it has the greater engineering depth: ROS 2, RTK-GPS navigation, and four-wheel-steering kinematics.

## System design (planned)
| Subsystem | Plan |
|---|---|
| **Drive & steering** | 4 hub motors with **four-wheel steering (4WS)**, each steered by a NEMA 17 stepper with an absolute angle sensor |
| **Cutting** | Brushless motor with an ESC driving a trimmer head under a printed shroud |
| **Navigation** | **RTK-GPS** for centimeter positioning, plus an IMU, on **ROS 2** running on a Raspberry Pi 4 |
| **Low-level control** | ESP32 for motor and sensor I/O |
| **Safety** | Ultrasonic sensors front and sides, front bumper, emergency stop button |
| **Docking station** | ESP32-controlled dock with charging contacts and guidance for automatic return |
| **Future module** | Swap-in attachment for **painting field lines** |

<p align="center"><img src="images/concept-docking-station.png" width="70%"></p>
<p align="center"><em>Concept of the docking station</em></p>

## Progress
- [x] Idea generation and evaluation with the supervisor (4 ideas, 5 documented meetings)
- [x] Comparative study and final project selection (Oct 2026)
- [x] Concept model, bill of materials, and cost estimate
- [ ] Literature review *(my task, in progress)*
- [ ] Detailed CAD and printed parts
- [ ] Build, ROS 2 integration, and field testing

## My role
Researching and reviewing the literature on mowing robots and autonomous navigation (shared with a teammate), and taking part in idea evaluation, system design, and the final project selection.
