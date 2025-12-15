## Splitter - Balun

These boards are intended to be used with the [RF-Toolkit](https://github.com/dd-solve/RF-Toolkit) </br>
to excite differential and common mode on the differential pairs.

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

### Balun Design

The used balun is a TC4-1T 1:4 (N²=4) with a bandwidth of 0.5 to 300 MHz. </br>

## Design Files Provided

This repository provides fabrication-ready outputs only:
- Schematic (PDF)
- Gerber and drill files
- Pick-and-place / position files
- Bill of Materials (BOM)
- CAD files

Editable KiCad source files are not included.

## License

This project is licensed under the MIT License – see the [LICENSE](MIT_License.txt) file for details.

The license applies to all schematic designs, PCB layouts, and documentation
contained in this repository.

The license applies to all KiCad schematic files, PCB layouts, and related
documentation in this repository.

© 2025 <D+D Solve Labs> </br>
Licensed under the MIT License

