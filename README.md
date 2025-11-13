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
