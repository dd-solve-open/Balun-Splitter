<QucsStudio Schematic 5.8>
<Properties>
View=-151.137,8.04282,1413.84,719.753,1.19097,199,0
Grid=10,10,1
DataSet=*.dat
DataDisplay=*.dpl
OpenDisplay=3
showFrame=0
FrameText0=Title \n @PATH@@FILE@
FrameText1=Drawn By:
FrameText2=Date: @DATE@
FrameText3=Revision:
</Properties>
<Symbol>
</Symbol>
<Components>
Pac P1 1 310 260 18 -26 0 "1"1"50 Ω"1"0 dBm"0"1 GHz"0"26.85"0"con_2"0
GND * 1 410 290 0 0 0
GND * 1 560 260 0 0 1
.SP SP1 1 150 390 0 9 0 "lin"1"0.1 GHz"1"10 GHz"1"100"1"no"0"1"0"2"0"none"0
sTr Tr1 1 510 260 -8 78 6 "1"1"2"1
TLIN TL1 1 610 190 -26 20 0 "50 Ω"1"1 mm"1"0 dB"0"26.85"0""0""0
TLIN TL2 1 600 330 -26 20 0 "50 Ω"1"1 mm"1"0 dB"0"26.85"0""0""0
Pac P2 1 690 230 18 -26 0 "2"1"100 Ω"1"0 dBm"0"1 GHz"0"26.85"0"con_2"0
R R1 1 690 290 -71 -26 3 "100 Ω"1"26.85"0"european"0"SMD0603"0
</Components>
<Wires>
310 230 480 230
310 290 410 290
410 290 480 290
540 250 540 260
540 260 540 270
540 260 560 260
540 190 580 190
690 320 690 330
540 330 570 330
690 190 690 200
640 190 690 190
630 330 690 330
</Wires>
<Diagrams>
<Rect 862 300 360 220 31 #c0c0c0 1 00 1 0 2e+09 1e+10 1 -10.7445 2 -2.91977 1 -1 0.5 1 -1 -1 -1 "" "" "">
	<Legend 10 -100 0>
	<"dB(S[1,1])" "" #0000ff 1 3 0 0 0 0 "">
	  <Mkr 4.5e+09 308 -70 3 1 0 0 0 50>
	<"dB(S[2,1])" "" #ff0000 1 3 0 0 0 0 "">
	  <Mkr 3.1e+09 -202 -260 3 1 0 0 0 50>
</Rect>
</Diagrams>
<Paintings>
</Paintings>
