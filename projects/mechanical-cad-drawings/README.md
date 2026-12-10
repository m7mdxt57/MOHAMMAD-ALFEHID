# Mechanical CAD & CAM

**Autodesk Inventor & Autodesk Fusion · 2024–2025**

3D part models turned into dimensioned engineering drawings: detail drawings with tolerances, fillets and hole callouts, plus assembly drawings with balloons and a parts list.

## Knuckle joint assembly (Inventor, 2024)
Five-part assembly: eye end, fork end, knuckle pin, collar, and pin.

<p align="center"><img src="drawings/knuckle-joint-assembly.png" width="95%"></p>

## Support, pin and hinge assembly (Inventor, 2024)
Assembly with parts list (support, Pin A, hinge B, arms, grip) and detail views of Pin B and Pin C.

<p align="center"><img src="drawings/support-pin-hinge-details.png" width="95%"></p>

## Slider mechanism assembly (Fusion, 2025)
Three-part mechanism: a rotating disc whose pin drives a slotted cross link guided by two supports. Orthographic, plan and isometric views with balloons.

<p align="center"><img src="drawings/assembly-2025.png" width="80%"></p>

## CNC machining programs for the slider mechanism (Fusion CAM, 2025)
I took the three parts of the slider mechanism through to manufacturing: I set up the stock, chose the tools, and generated the CNC milling toolpaths in Fusion's Manufacture workspace, and then produced a setup sheet for each program.

<p align="center">
  <img src="cam/base-cam-setup.png" width="32%">
  <img src="cam/disc-cam-setup.png" width="32%">
  <img src="cam/stick-cam-setup.png" width="32%">
</p>

| Part | Stock (mm) | Operations | Tools | Est. cycle time |
|---|---|---|---|---|
| Base | 60 × 200 × 50 | Facing, adaptive clearing, contour, 2D contour, flat, parallel finishing | 20 mm face mill, 6 mm flat & ball end mills | 1 h 13 min |
| Disc | 91 × 91 × 17 | Facing, 2D pocket, adaptive clearing, contour, parallel finishing | 20 mm face mill, 3 mm flat, 2 mm & 1 mm ball end mills | 2 h 28 min |
| Cross link (stick) | 95 × 225 × 15 | Facing, two 2D contours, adaptive clearing | 20 mm face mill, 3 mm & 1 mm flat end mills | 23 min |

All programs run at up to 5,000 rpm and 1,000 mm/min feed.

## Skills shown
- Part modeling and assembly constraints
- Orthographic and section views, dimensioning, fillets and hole callouts
- Bill of materials, balloons, and title blocks
- CAM: stock setup, tool selection, 2D and 3D milling strategies (adaptive, contour, pocket, parallel), setup sheets
