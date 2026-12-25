# CAD models

[![tests](https://github.com/sewonzion86/cad-models/actions/workflows/tests.yml/badge.svg)](https://github.com/sewonzion86/cad-models/actions/workflows/tests.yml)

Six mechanical assemblies, modelled part by part with scripted CAD. The pump, the valves and the quadcopter come as STEP files for any CAD program, and as STL files that GitHub shows in 3D. Open one and turn it around with the mouse.

<table>
<tr>
<td width="50%" valign="top">
<img src="centrifugal-pump/images/cut_open.jpg" alt="Centrifugal pump, cut open" width="100%">
<h3>Centrifugal pump</h3>
Volute casing, impeller, mechanical seal, and a shaft on two ball bearings. 16 named parts, 306 × 366 × 301 mm.<br>
3D view: <a href="centrifugal-pump/Centrifugal_Pump_Cutaway.stl">cut open</a> · <a href="centrifugal-pump/Centrifugal_Pump_Assembly.stl">complete</a><br>
STEP: <a href="centrifugal-pump/Centrifugal_Pump_Cutaway.step">cut open</a> · <a href="centrifugal-pump/Centrifugal_Pump_Assembly.step">complete</a>
</td>
<td width="50%" valign="top">
<img src="dn50-valves/images/three_valves.jpg" alt="Gate, ball and butterfly valve" width="100%">
<h3>Three valves for a 50 mm pipe</h3>
Gate, ball and butterfly valve with all their moving parts: 21, 10 and 9 bodies.<br>
3D view: <a href="dn50-valves/Gate_Valve_DN50_Section.stl">gate, cut in half</a> · <a href="dn50-valves/Ball_Valve_DN50_Section.stl">ball, cut in half</a> · <a href="dn50-valves/Butterfly_Valve_DN50.stl">butterfly</a><br>
<a href="dn50-valves">All STEP files</a>
</td>
</tr>
<tr>
<td valign="top">
<img src="quadcopter-450/images/front.jpg" alt="Quadcopter" width="100%">
<h3>Quadcopter, 450 mm class</h3>
Frame, motors, propellers, speed controllers, flight controller, battery and GPS mast. 83 bodies, all with names.<br>
<a href="quadcopter-450/Quadcopter_Kit_450_Assembly.stl">3D view</a> · <a href="quadcopter-450/Quadcopter_Kit_450_Assembly.step">STEP</a>
</td>
<td valign="top">
<img src="gearbox/images/exploded.jpg" alt="Two-stage helical gearbox, exploded" width="100%">
<h3>Two-stage helical gearbox</h3>
Split housing, three shafts and two pairs of helical gears. The exploded view shows the order of assembly.<br>
<a href="gearbox/images">Pictures</a>
</td>
</tr>
<tr>
<td valign="top">
<img src="rocket-engine/images/cut_open.jpg" alt="Liquid rocket engine, cut open" width="100%">
<h3>Liquid rocket engine</h3>
Injector plate, chamber and bell nozzle with a coolant ring at the exit. The mount on top lets the engine swivel.<br>
<a href="rocket-engine/images">Pictures</a>
</td>
<td valign="top">
<img src="turbofan/images/cut_open.jpg" alt="Turbofan, cut open" width="100%">
<h3>Turbofan</h3>
Fan, compressor and turbine stages inside a nacelle that is cut open along its length.<br>
<a href="turbofan/images">Pictures</a>
</td>
</tr>
</table>

## Checked files

`tools/check_models.py` reads every STL and STEP file and writes [models.csv](models.csv).

- All nine surfaces are closed.
- The two section models hold half the material of the complete valve, within 1%.
- The valve pack holds exactly the material of the three single valves.

```bash
pip install -r requirements.txt
python tools/check_models.py
python -m pytest -q
```

## Limits

These are models for design studies and pictures. They have no tolerances and no stress analysis, so they are not ready for manufacture.

---

Sewon Zion S, B.E. Aeronautical Engineering. More projects: [github.com/sewonzion86](https://github.com/sewonzion86)
