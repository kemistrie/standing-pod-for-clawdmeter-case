# Standing Pod for Clawdmeter Case

A 3D-printable charging dock for the **Clawdmeter desk buddy** — the little
robot drops its four feet into the pod, the USB-C right-angle plug disappears
into a channel underneath, and the cable leaves through the back. The robot
keeps its slightly leaning, characterful stance while charging.

<p>
  <img src="images/pod_render.png" alt="Render of the standing pod" width="380">
  <img src="images/printed_pod.jpg" alt="Printed pod in orange PLA" width="380">
</p>

## What you need

- A printed **Clawdmeter Case** ("Claude desk buddy") by **Juppi** —
  [MakerWorld model 3116911](https://makerworld.com/en/models/3116911) —
  this pod is designed around that case's foot geometry
- A **Waveshare ESP32-C6-Touch-AMOLED-2.16** running the
  [Clawdmeter firmware](https://github.com/HermannBjorgvin/Clawdmeter)
  by HermannBjorgvin
- A **USB-C right-angle adapter** (L-shape, head up to ~13 mm wide) plus a
  regular USB-C cable

## Printing

Print `clawdmeter_standing_pod.stl` with the large bottom face on the bed.
All pockets open upward, so there are **no supports and no bridging**.
0.2 mm layers, PLA, ~15 % infill (roughly 25–35 g of filament).
Any material works — it just stands there looking pretty.

## Design notes

- Outer footprint 66.4 × 40 mm with 6 mm rounded corners — exactly the width
  of the case, so pod and robot read as one object. Height 26 mm.
- Four foot slots with 0.4 mm clearance per side; the feet sink in only
  **4 mm**, so the robot keeps its proud, slightly tilted stance instead of
  drowning in the pod.
- Slots are 28 mm long: the angled heels of the feet need the extra run-out,
  otherwise they ride the back edge and the robot stands unnaturally straight
  (ask me how I know).
- Central channel: 15 mm wide, floor at 4 mm, open at the top and the back —
  the right-angle plug sits inside it and the cable routes out behind the pod.

## Customizing

`generate_dock.py` regenerates the STL from parameters
(`pip install trimesh manifold3d shapely numpy`, then run it).
Foot positions, clearances, sink depth, channel width and footprint rounding
are all plain variables at the top of the script.

## Credits

- Case: [Clawdmeter Case by Juppi on MakerWorld](https://makerworld.com/en/models/3116911)
- Firmware & original project: [HermannBjorgvin/Clawdmeter](https://github.com/HermannBjorgvin/Clawdmeter)
- Board: [Waveshare ESP32-C6-Touch-AMOLED-2.16](https://docs.waveshare.com/ESP32-C6-Touch-AMOLED-2.16)

This repository contains only the pod model and its generator — no fonts,
mascots or other third-party assets. Not affiliated with Anthropic.

## License

[CC BY 4.0](LICENSE) — print it, remix it, sell it, just say where it came from.
