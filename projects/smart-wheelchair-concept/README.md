# Smart Wheelchair for Hospitals (Concept Design)

**Introduction to Engineering · Team of 4 · Umm Al-Qura University · May 2023**

A concept proposal for a smart wheelchair that helps patients with disabilities move around a hospital on their own. It was my first engineering design project, and it set the direction for my interest in mechatronics.

<p align="center"><img src="images/cover.png" width="80%"></p>

## Problem
Patients who can't push a wheelchair depend on staff to move between departments. We broke the challenge into three problems:
- **Movement:** how the chair drives itself through the building
- **Commands:** how the chair receives orders from the patient
- **Location:** how the hospital knows where each chair is

## Proposed system
| Subsystem | Idea |
|---|---|
| **Navigation map** | The hospital's 2D floor plans and 3D model are stored in the chair's memory, so it can plan routes between departments |
| **Thermal sensor** | A thermal camera detects people in the chair's path so it can slow down or steer around them |
| **App and wearable** | The patient picks a destination from a phone app or a wrist device, and staff can see each chair's location on a map |
| **Programming** | Control software ties the sensor, map, and commands together |

<p align="center">
  <img src="images/navigation-map.png" width="49%">
  <img src="images/thermal-sensor.png" width="49%">
</p>
<p align="center">
  <img src="images/system-components.png" width="49%">
  <img src="images/app-and-wearable.png" width="49%">
</p>

## What I took from it
Breaking a user's problem into subsystems (sensing, control, interface) before choosing hardware. I later applied the same approach to the [Smart Mosque Lighting System](../smart-mosque-lighting).
