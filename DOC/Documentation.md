---
title: Balun-Splitter 
company: D+D Solve Labs
board_name: Balun / Splitter
variant: release
revision: A
date: 
highlight: github-light
stylesheet: dd_solve_labs.css
kicad_theme: D+D Solve Labs
dark_mode: True
---

# Stackup / Impedance



<table>
  <tr>
    <td align="center" valign="middle">
      <img src="./images/stackup_dark.png" width="800">
    </td>
    <td valign="middle">
      <b>UNBAL</b>: width = 0.4 mm, Z<sub>0</sub> = 50 Ω<br>
      <b>BAL+</b>: width = 0.4 mm, Z<sub>0</sub> = 50 Ω<br>
      <b>BAL+</b>: width = 0.4 mm, Z<sub>0</sub> = 50 Ω<br>
      <b>SPL0</b>: width = 0.4 mm, Z<sub>0</sub> = 50 Ω<br>
      <b>SPL1</b>: width = 0.4 mm, Z<sub>0</sub> = 50 Ω<br>
      <b>SPL2</b>: width = 0.4 mm, Z<sub>0</sub> = 50 Ω<br>
    </td>
  </tr>
</table>

# Dimension / Drills

|                 Dimensions              |                        Drills             |
| :-------------------------------------: | :-------------------------------------------------------: |
| ![{User.Drawings,User.5,Edge.Cuts}](./images/dimensions.png =400) | ![{Drill}](./images/drills.png =400) |

# Fabrication Notes

- Fabrication house: [JLCPCB](www.jlcpcb.com)
- Minimum Track Width: 0.4 mm
- Minimum Via Size: 0.45 mm
- Minimum Via Drill: 0.25 mm
- All vias filled with resin and capped
- Use Sn62/Pb36/Ag2 with Flux ROL0 solder paste

# Layers

## L1 (Top - Signal)

![{Edge.Cuts,F.Cu}](./images/fcu.png =400)

## L2 (Inner 1 - GND)

![{Edge.Cuts,In1.Cu}](./images/in1.png =400)

## L3 (Inner 2 - GND)

![{Edge.Cuts,In2.Cu}](./images/in2.png =400)

## L4 (Bottom - GND)

![{B.Cu}](./images/bcu.png =400)
_flipped_

# Renders

|                          Top View                          |                        Bottom View                        |
| :--------------------------------------------------------: | :-------------------------------------------------------: |
| ![{Render/front/90/0/0}](./images/render-display.png =400) | ![{Render/bottom/0/0/360}](./images/back-render.png =400) |

## Assembly

|                              Top View                              |                     Bottom View                   |
| :----------------------------------------------------------------: | :-----------------------------------------------: |
| ![{Edge.Cuts,F.Mask,F.Courtyard}](./images/front-assembly.png =400) | ![{B.Mask,B.Courtyard}](./images/bottom-assembly.png =400) |


# Additional Information

> [!NOTE]
> JLCPCB etching of 0.015 mm, therefore 0.4 mm width becomes 0.37 mm -> 50 Ohm.



