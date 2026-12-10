# Smart Parking System 🚧 In progress

**Industrial Automation and Communications · Final project · 2026**

> This project is still being built. This page is updated as the work moves forward.

A **PLC-controlled** scale model of an automated **rotary (vertical carousel) parking system**. Car pallets hang from a belt loop that rotates to bring an empty pallet down to the entry level, so many cars can park in the footprint of two.

<p align="center">
  <img src="images/01_iso_entry.png" width="49%">
  <img src="images/03_front_view_X.png" width="49%">
</p>

## Design so far (v5.3)
- **Drive:** a GT2 timing belt loop running between a 186 mm drive wheel and an idler wheel on 608 bearings, powered through a motor mount tower and an 8 mm to 5 mm shaft coupling.
- **Pallets:** 12 pallet hangers on carrier triangles clamped to the belt, with side rails and end stops on each pallet. One carrier is marked as the **home** position for referencing.
- **Structure:** two tower ladders with portals and tie bars hold the wheels, plus an entry ramp.
- **Sensing and access:** posts for **E3F photoelectric sensors** at the entry and overhang, a **servo-driven gate**, and an electronics tray for the wiring.
- **Control:** a **PLC** reads the photoelectric sensors and drives the carousel motor and the entry gate.

<p align="center">
  <img src="images/06_entry_gate_detail.png" width="32%">
  <img src="images/07_drive_detail.png" width="32%">
  <img src="images/08_pallet_belt_detail.png" width="32%">
</p>

## Manufacturing
- Full assembly modeled in CAD and exported as STEP.
- **3D-printed parts:** 25 part designs (84 printed parts in total), prepared for FDM printing in **PETG** (0.4 mm nozzle, 0.2 mm layers).
- **Laser-cut parts:** base plates, track plate, pallet floors, and the gate boom, exported as DXF.
- Parts are oriented and toleranced for printing (holes pre-sized for FDM, no scaling). See [`print-list.csv`](print-list.csv) for quantities, infill, and supports.

## Next steps
- [ ] Print and assemble the structure and belt drive
- [ ] Wire the sensors, gate servo, and motor driver to the PLC
- [ ] Write the PLC program: homing, pallet indexing, and gate sequence
- [ ] Test and record a demo video
