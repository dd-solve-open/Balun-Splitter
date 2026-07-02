## Splitter - Balun

These boards are designed to excite differential and common mode on differential pairs.
For example in the [RF-Toolkit](https://github.com/dd-solve/RF-Toolkit) for measuring Zeven and Zodd.

<img src="readme_images/readme_image.jpg" width="500" alt="Readme" />

### Stackup


| **Layer**        |     **Material**     | Thickness [oz] / [µm]|ε<sub>r</sub>|
|--------------------|--------------------|---|--|
| **Top**          | Copper |1 / 35||
| **Dielectric**       | Prepreg|210.40|4.4|
| **Inner Layer L2**  | Copper |0.5 / 15.2||
| **Dielectric**       | Core |1065|4.6|
| **Inner Layer L3**  | Copper |0.5 / 15.2||
| **Dielectric**       | Prepreg|210.40|4.4|
| **Bottom**          | Copper |1 / 35|


The microstrip impedance Z<sub>0</sub> is designed for the value of 50 Ohm, therefore a nominal width of 0.37 mm,</br> 
accounting for the total manufacturing etching of 30 µm the compensated line will be 0.4 mm.

### Splitter Design

The splitter is a resistive one, each branch has a resistance of Z<sub>0</sub>/3 + Z<sub>0</sub> of the line. 

|Return Loss |  Output Return Loss  |
|--------------|--------|
|![Return-Loss-Splitter](readme_images/Splitter_RL.png)|![OutReturn-Loss-Splitter](readme_images/Splitter_OutRL.png)|

|Insertion Loss |  Isolation  |
|--------------|--------|
|![Insertion-Loss-Splitter](readme_images/Splitter_IL.png)|![Isolation-Splitter](readme_images/Splitter_ISOL.png)|


___
### Balun Design

The used balun is designed for a and a TC2-1T+, and a TC4-1T 1:4 (N²=4) with a bandwidth of 0.5 to 300 MHz</br>


![Return-Loss](readme_images/Balun_RL.png)

|Isertion Loss |  CMRR  |
|--------------|--------|
|![Insertion_Loss_TC2](readme_images/Balun_IL_TC2-1T.png)|![CMRR_TC2](readme_images/CMRR_TC2-1T.png)|
|![Insertion_Loss_TC4](readme_images/Balun_IL_TC4-1T.png)|![CMRR_TC2](readme_images/CMRR_TC4-1T.png)|

## Design Files Provided

This repository provides fabrication-ready outputs only:
- Schematic (PDF)
- Gerber and drill files
- Pick-and-place / position files
- Bill of Materials (BOM)
- CAD files

Editable KiCad source files are not included.

## Disclaimer

This project is provided "as is" without warranty of any kind, express or implied.

The authors and contributors make no guarantees regarding the accuracy, reliability,
performance, or suitability of the hardware design, measurements, simulations,
or documentation for any particular application.

This project is intended for educational, experimental, and research purposes in
the fields of RF engineering, signal integrity, and high-speed PCB design.

The user is responsible for:
- verifying the design before manufacturing
- ensuring compliance with applicable regulations and standards
- evaluating electrical, thermal, and mechanical limitations
- using appropriate safety procedures when operating test equipment

Measurements and results presented in this repository depend on the specific test
setup, calibration procedure, equipment, and environmental conditions. Results may
differ when reproduced with different instruments or configurations.

The authors are not liable for any direct, indirect, incidental, or consequential
damages resulting from the use, modification, manufacture, or application of this
project.

By using this project, you acknowledge that you understand and accept these terms.

## License

This project is released as open hardware.

### Hardware Design Files

The hardware design files, including PCB layouts, schematics, CAD files, fabrication files
(Gerbers, drill files), and related hardware documentation are licensed under:

**CERN Open Hardware Licence Version 2 - Permissive (CERN-OHL-P-2.0)**

You are free to:
- use and study the design
- modify the design
- manufacture hardware based on this design
- distribute original or modified versions

The licence terms apply to the hardware design documentation and associated design files.

Full licence text:
https://ohwr.org/cernohl

