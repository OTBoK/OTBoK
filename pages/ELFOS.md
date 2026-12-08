---
title: "ELFOS - a Control System for Multiple Stepper Motors"
permalink: /ELFOS/
pmwiki: Main.ELFOS
last_modified: 2026-12-07
---

## Overview

<figure class="frame right" style="width: 500px"><img alt="ELFOS v3 Splash Screen" loading="lazy" src="../assets/images/wiki/Splash_RE2.jpg"/><figcaption><strong>ELFOS v3 Splash Screen</strong></figcaption></figure>

Ed L. French (ELF) created an operating system to make use of stepper motors on the rose engine lathe significantly easier. This system is based on the [Teensy Microcontroller](../TeensyMicrocontroller/) and uses a [Nextion Human Machine Interface](../Nextion/) touch screen.

This system was developed to

1. Automate the mundane tasks
2. Provide for the use of stepper motors
3. Provide for electronically synchronizing multiple activities (much like other OT equipment is synchronized using mechanical linkages)
4. Provide a way to do this for users who are not strongly computer-literate by using an intuitive, touch-screen interface

ELFOS versions are outlined below.

<table class="grid"><tr><td>
<p><span class="c-white"> <strong>Version</strong></span>
</p></td><td>
<p><span class="c-white"> <strong>Spindle</strong></span>
</p></td><td>
<p><span class="c-white"> <strong>X Axis</strong></span>
</p></td><td>
<p><span class="c-white"> <strong>Y Axis</strong></span>
</p></td><td>
<p><span class="c-white"> <strong>B Axis</strong></span>
</p></td><td>
<p><span class="c-white"> <strong>M3 Axis</strong><sup><small>1</small></sup></span>
</p></td><td>
<p><span class="c-white"> <strong>M4 Axis</strong><sup><small>2</small></sup></span>
</p></td><td>
<p><span class="c-white"> <strong>Comments</strong></span>
</p></td></tr><tr><td>
<p><strong><span class="c-size" style="font-size: 120%">2</span></strong>
</p></td><td>
<p><strong><span class="c-size" style="font-size: 144%">✓</span></strong>
</p></td><td>
<p><strong><span class="c-size" style="font-size: 144%">✓</span></strong>
</p></td><td>
<p><strong><span class="c-size" style="font-size: 144%">✓</span></strong>
</p></td><td>
<p><strong><span class="c-size" style="font-size: 144%">✓</span></strong>
</p></td><td>
</td><td>
</td><td>
<p>Version 2 has been deprecated.  Upgrading to version 3 is recommended.
</p></td></tr><tr><td>
<p><strong><span class="c-size" style="font-size: 120%">3</span></strong>
</p></td><td>
<p><strong><span class="c-size" style="font-size: 144%">✓</span></strong>
</p></td><td>
<p><strong><span class="c-size" style="font-size: 144%">✓</span></strong>
</p></td><td>
<p><strong><span class="c-size" style="font-size: 144%">✓</span></strong>
</p></td><td>
</td><td>
<p><strong><span class="c-size" style="font-size: 144%">✓</span></strong>
</p></td><td>
<p><strong><span class="c-size" style="font-size: 144%">✓</span></strong>
</p></td><td>
<p> 
</p></td></tr></table>

**<u>Notes</u>:**

1. M3 (motor 3) is a configurable axis, and is often used for controlling the [rosette phaser / multiplier](../RosettePhaserMultiplier/)
2. M4 (motor 4) is a configurable axis, and is easily used for spherical slide

## Usage Notes

The
[ELFOS V3 User Manual](https://mdfre2.colvintools.com/ELFOSv3/)
contains a number of calculators which make some operations easier. Examples of this include:

* Dynamic rosette phasing with lobe multiplication
* Using the Recip function to make a basket weave pattern

The on-line manual also includes instructions for topics like

* Adding threads to an object

## How it works

The system is comprised of these key components:

<table class="layout"><tr><td colspan="3">
<p> <span class="c-size" style="font-size: 173%"><strong>1</strong></span>
</p><figure class="frame right" style="width: 300px"><img alt="Nextion Human Machine Interface in 3D-Printed Case" loading="lazy" src="../assets/images/wiki/NextionInCase.png"/><figcaption><strong>Nextion Human Machine Interface<br class="clearboth"/>in 3D-Printed Case</strong></figcaption></figure>
<p>A <a href="../Nextion/">Nextion Human Machine Interface</a> touch screen which is the manner by which the artist interacts with the system.  Ed's software includes the screen configurations for the Nextion display.
</p>
<p>This display is often-times many feet away from the rest of the system, tethered by a single cable.  Ed has developed a 3D-printed case for both the 4.3" and the 7" displays, and the 3D printing designs are on his GitHub page.
</p></td></tr><tr><td>

</td><td>
<p> 
</p></td></tr><tr><td colspan="3">
<p> <span class="c-size" style="font-size: 173%"><strong>2</strong></span>
</p><figure class="frame right" style="width: 200px"><img alt="Teensy Microcontroller on 5-axis PCB" loading="lazy" src="../assets/images/wiki/TeensyOnPCBv3.png"/><figcaption><strong>Teensy Microcontroller <br class="clearboth"/>on 5-axis PCB</strong></figcaption></figure>
<p>A <a href="../TeensyMicrocontroller/">Teensy Microcontroller</a> is used to perform the actions selected by the user on the Nextion display.  It performed the real-time computation to synchronize all the movement on the selected axes (AKA, stepper motors).  Ed's software includes all the programming necessary for this.
</p>
<figure class="frame left" style="width: 200px"><img alt="Teensy Microcontroller" loading="lazy" src="../assets/images/wiki/Teensy35.png"/><figcaption><strong>Teensy Microcontroller</strong></figcaption></figure>
<p>Ed has also developed a <a href="https://en.wikipedia.org/wiki/Printed_circuit_board">printed circuit board</a> (PCB) for more easily connecting all the electronics needed for the Teensy.  This 5-axis PCB is used by the Teensy to connect to the Nextion display and the stepper motors via drivers.
</p>
<p>There are Teensy microcontrollers supported by ELFOS at this time:
</p>

<table class="grid"><tr><td><strong>Microcontroller</strong></td><td><strong>Comments</strong></td><td><strong>Supports</strong></td><td><strong>Limitations</strong></td></tr>
<tr><td><strong>Teensy 3.2</strong></td><td>This microcontroller is fundamentally the same as a 3.5</td><td>5 axes</td><td>This microcontroller does not have enough pins to support use of limit switches, a cutoff switch, nor an <a href="https://mdfre2.colvintools.com/ELFOSv3/Config-More-Auxillary-Pin.html">auxiliary pin</a>.  Also, it is no longer being made, so it is relatively hard to find.</td></tr>
<tr><td><strong>Teensy 3.5</strong></td><td>This is the standard microcontroller which was used by most</td><td>5 axes</td><td>It is no longer being made, so it is hard to find.</td></tr>
<tr><td><strong>Teensy 3.6</strong></td><td>This microcontroller is faster than the 3.5</td><td>5 axes</td><td>This microcontroller is more sensitive to voltage spikes than the 3.5.  Also, it is no longer being made, so it is hard to find.</td></tr>
<tr><td><strong>Teensy 4.1</strong></td><td>Version 3.14 now supports this Teensy</td><td>5 axes</td><td></td></tr>
</table>
</td></tr><tr><td>

</td><td>
<p> 
</p></td></tr><tr><td colspan="3">
<p> <span class="c-size" style="font-size: 173%"><strong>3</strong></span>
</p><figure class="frame right" style="width: 150px"><img alt="DM542T Stepper Driver" loading="lazy" src="../assets/images/wiki/DM542T.png"/><figcaption><strong>DM542T Stepper Driver</strong></figcaption></figure>
<p>Each stepper motor is connected to a stepper driver.  The one typically used is either:
<ol>
<li>StepperOnline DM542T which can accommodate a lot of options with only changes to DIP switch settings.</li>
<li>Pololu DRV8825 is used by some and has the advantage that it mounts onto the PCB.  However, it does require more work to ensure it is correctly setup or the chip can be overloaded, necessitating replacement.
</li>
</ol>
</p>
<p>The </p>
<p>A separate driver is needed for the spindle and for each axis.
</p></td></tr></table>

## Notes on making one

Ed has maintains the complete code base for the system on [GitHub](https://github.com/elfren/RoseEngine_SpindleAndAxis).

The documentation for building the system, along with the components required is on the [MDF Rose Engine Library](https://mdfre2.colvintools.com/). The key documents are on the 2nd shelf. The manuals of note in the <cite>Instructions for Building the Control System for Multiple Stepper Motors</cite> include:

1. ELFOS Hardware: General Instructions & BOM (Volume 1, Part 1), which outlines the bill of materials for the system,
2. ELFOS Hardware: Electronics (Volume 1, Part 3), which outlines how to build the system, and
3. ELFOS Software: Installing & Upgrading the System (Volume 2)

### Microcontrollers Supported

<table class="grid">
	<tr>
		<td rowspan="2"><p><span class="c-white"> <strong>ELFOS</strong><br/><strong>Ver</strong></span></p></td>
		<td colspan="4"><p><span class="c-white"> <strong>Microcontroller</strong></span></p></td>
		<td rowspan="2"><p><span class="c-white"> <strong>Comments</strong></span></p></td>
	</tr>
	<tr>
		<td><p><span class="c-white"> <strong>Teensy 3.2</strong></span></p></td>
		<td><p><span class="c-white"> <strong>Teensy 3.5</strong></span></p></td>
		<td><p><span class="c-white"> <strong>Teensy 3.6<sup><small>3</small></sup></strong></span></p></td>
		<td><p><span class="c-white"> <strong>Teensy 4.1<sup><small>4</small></sup></strong></span></p></td>
	</tr>
	<tr>
		<td><p><strong><span class="c-size" style="font-size: 120%">2</span></strong></p></td>
		<td><p><span class="c-green"> <span class="c-size" style="font-size: 144%">✔</span></span></p></td>
		<td><p><span class="c-green"> <span class="c-size" style="font-size: 144%">✔</span></span></p></td>
		<td><p><span class="c-green"> <span class="c-size" style="font-size: 144%">✔</span></span></p></td>
		<td><p><span class="c-red"> <span class="c-size" style="font-size: 120%">⨯</span></span></p></td>
		<td><p>Version 2 has been deprecated.  Upgrading to version 3 is recommended.  When using a Teensy 3.2, a microSD card reader is needed for loading the INI file.  This connects via the SPI connections.</p></td>
	</tr>
	<tr>
		<td><p><strong><span class="c-size" style="font-size: 120%">3.0.5</span></strong></p></td>
		<td><p><span class="c-green"> <span class="c-size" style="font-size: 144%">✔</span></span></p></td>
		<td><p><span class="c-green"> <span class="c-size" style="font-size: 144%">✔</span></span></p></td>
		<td><p><span class="c-green"> <span class="c-size" style="font-size: 144%">✔</span></span></p></td>
		<td><p><span class="c-red"> <span class="c-size" style="font-size: 120%">⨯</span></span></p></td>
		<td><p>When using a Teensy 3.2, a microSD card reader is needed for loading the INI file.  This connects via the SPI connections. The Teensy 4.1 is not supported.</p></td>
	</tr>
	<tr>
		<td><p><strong><span class="c-size" style="font-size: 120%">3.0.8</span></strong></p></td>
		<td><p><span class="c-red"> <span class="c-size" style="font-size: 120%">⨯</span></span></p></td>
		<td><p><span class="c-green"> <span class="c-size" style="font-size: 144%">✔</span></span></p></td>
		<td><p><span class="c-green"> <span class="c-size" style="font-size: 144%">✔</span></span></p></td>
		<td><p><span class="c-red"> <span class="c-size" style="font-size: 120%">⨯</span></span></p></td>
		<td><p>The Teensy 3.2 and Teensy 4.1 are not supported.</p></td>
	</tr>
	<tr>
		<td><p><strong><span class="c-size" style="font-size: 120%">3.1.4+</span></strong></p></td>
		<td><p><span class="c-red"> <span class="c-size" style="font-size: 120%">⨯</span></span></p></td>
		<td><p><span class="c-green"> <span class="c-size" style="font-size: 144%">✔</span></span></p></td>
		<td><p><span class="c-green"> <span class="c-size" style="font-size: 144%">✔</span></span></p></td>
		<td><p><span class="c-green"> <span class="c-size" style="font-size: 144%">✔</span></span></p></td>
		<td><p>The Teensy 3.2 is not supported.</p></td>
	</tr>
</table>

### Displays Supported

<table class="grid">
	<tr>
		<td rowspan="2"><p><span class="c-white"> <strong>ELFOS</strong><br/><strong>Ver</strong></span></p></td>
		<td rowspan="2"><p><span class="c-white"> <strong>Printed</strong><br/><strong>Circuit</strong><br/><strong>Board</strong></span></p></td>
		<td colspan="3"><p><span class="c-white"> <strong>Nextion Display Options</strong></span></p></td>
		<td rowspan="2"><p><span class="c-white"> <strong>Comments</strong></span></p></td>
	</tr>
	<tr>
		<td><p><span class="c-white"> <strong>4.3”</strong><br/><strong>Enhanced</strong></span></p></td>
		<td><p><span class="c-white"> <strong>5”</strong><br/><strong>Intelligent</strong></span></p></td>
		<td><p><span class="c-white"> <strong>7”</strong><br/><strong>Intelligent</strong></span></p></td>
	</tr>
	<tr>
		<td rowspan="2"><p><strong><span class="c-size" style="font-size: 120%">2</span></strong></p></td>
		<td><p>4-axis</p></td>
		<td><p><span class="c-green"> <span class="c-size" style="font-size: 144%">✔</span></span></p></td>
		<td><p><span class="c-red"> <span class="c-size" style="font-size: 120%">⨯</span></span></p></td>
		<td><p><span class="c-red"> <span class="c-size" style="font-size: 120%">⨯</span></span></p></td>
		<td rowspan="2"><p>Version 2 has been deprecated.  Upgrading to version 3 is recommended.</p></td>
	</tr>
	<tr>
		<td><p>5-axis</p></td>
		<td><p><span class="c-green"> <span class="c-size" style="font-size: 144%">✔</span></span></p></td>
		<td><p><span class="c-red"> <span class="c-size" style="font-size: 120%">⨯</span></span></p></td>
		<td><p><span class="c-red"> <span class="c-size" style="font-size: 120%">⨯</span></span></p></td>
	</tr>
	<tr>
		<td rowspan="2"><p><strong><span class="c-size" style="font-size: 120%">3.0.5</span></strong></p></td>
		<td><p>4-axis</p></td>
		<td><p><span class="c-green"> <span class="c-size" style="font-size: 144%">✔</span></span></p></td>
		<td><p>not<br/>recommended</p></td>
		<td><p>not<br/>recommended</p></td>
		<td rowspan="2"><p>When using any of the Nextion Intelligent displays, a 5-axis PCB is recommended.  That board has circuitry to handle the higher voltages used on these displays.  This can particularly be an issue if you are using a Teensy 3.6.</p></td>
	</tr>
	<tr>
		<td><p>5-axis</p></td>
		<td><p><span class="c-green"> <span class="c-size" style="font-size: 144%">✔</span></span></p></td>
		<td><p><span class="c-green"> <span class="c-size" style="font-size: 144%">✔</span></span></p></td>
		<td><p><span class="c-green"> <span class="c-size" style="font-size: 144%">✔</span></span></p></td>
	</tr>
	<tr>
		<td rowspan="2"><p><strong><span class="c-size" style="font-size: 120%">3.0.8+</span></strong></p></td>
		<td><p>4-axis</p></td>
		<td><p><span class="c-red"> <span class="c-size" style="font-size: 120%">⨯</span></span></p></td>
		<td><p>not<br/>recommended</p></td>
		<td><p>not<br/>recommended</p></td>
		<td rowspan="2"><p>Use of the 5-axis PCB is highly recommended for the reasons mentioned above.</p></td>
	</tr>
	<tr>
		<td><p>5-axis</p></td>
		<td><p><span class="c-red"> <span class="c-size" style="font-size: 120%">⨯</span></span></p></td>
		<td><p><span class="c-green"> <span class="c-size" style="font-size: 144%">✔</span></span></p></td>
		<td><p><span class="c-green"> <span class="c-size" style="font-size: 144%">✔</span></span></p></td>
	</tr>
</table>

### Stepper Motor Drivers Supported

<table class="grid">
	<tr>
		<td rowspan="2"><p><span class="c-white"> <strong>ELFOS</strong><br/><strong>Ver</strong></span></p></td>
		<td colspan="2"><p><span class="c-white"> <strong>Driver Options</strong></span></p></td>
		<td rowspan="2"><p><span class="c-white"> <strong>Comments</strong></span></p></td>
	</tr>
	<tr>
		<td><p><span class="c-white"> <strong>StepperOnline</strong><br/><strong>DM542T</strong><sup><small>1</small></sup></span></p></td>
		<td><p><span class="c-white"> <strong>Pololu</strong><br/><strong>DRV8825<sup><small>2</small></sup></strong></span></p></td>
	</tr>
	<tr>
		<td><p><strong><span class="c-size" style="font-size: 120%">2</span></strong></p></td>
		<td><p><span class="c-green"> <span class="c-size" style="font-size: 144%">✔</span></span></p></td>
		<td><p><span class="c-green"> <span class="c-size" style="font-size: 144%">✔</span></span></p></td>
		<td><p>Version 2 has been deprecated.  Upgrading to version 3 is recommended.</p></td>
	</tr>
	<tr>
		<td><p><strong><span class="c-size" style="font-size: 120%">3.0.5</span></strong></p></td>
		<td><p><span class="c-green"> <span class="c-size" style="font-size: 144%">✔</span></span></p></td>
		<td><p><span class="c-green"> <span class="c-size" style="font-size: 144%">✔</span></span></p></td>
		<td><p>Other drivers can also be used, but these have been extensively tested.</p></td>
	</tr>
	<tr>
		<td rowspan="2"><p><strong><span class="c-size" style="font-size: 120%">3.0.8+</span></strong></p></td>
		<td><p><span class="c-green"> <span class="c-size" style="font-size: 144%">✔</span></span></p></td>
		<td><p><span class="c-green"> <span class="c-size" style="font-size: 144%">✔</span></span></p></td>
		<td rowspan="2"><p>Other drivers can also be used, but these have been extensively tested.</p></td>
	</tr>
</table>

**<u>Notes</u>:**

1. The [StepperOnline DM542T](https://www.omc-stepperonline.com/digital-stepper-driver-1-0-4-2a-20-50vdc-for-nema-17-23-24-stepper-motor-dm542t) requires less re-configuration as options or connections change. However, it also requires more space than the on-board Pololu DRV8825s.
2. The [Pololu DRV8825](https://www.pololu.com/product/2133) mounts onto the printed circuit board (PCB). However, it does require more work to ensure it is correctly setup or the chip can be overloaded, necessitating replacement.
3. The Teensy 3.6 is faster than the 3.5; however that extra speed is really not needed. Additionally, the pins on the Teensy 3.6 are more sensitive to over voltages than the Teensy 3.5. This voltage sensitivity can be more problematic when using a Nextion Intelligent display as these use higher voltages for communications than the Nextion Enhanced displays (5V vs 3.3V).
4. The Teensy 4.1 is not supported at this time by the code library used with ELFOS.

If you pursue making one of these, consider the 7" display options. The larger screen is much nicer to use than the 4.3" display, though it does take up more space.

## More Information

#### Web Sites

* [3D-printable Enclosure for 4.3" Nextion Display](https://mdfre2.colvintools.com/3DPrint-ELFOS.html)
* [3D-printable Enclosure for 7" Nextion Display](https://mdfre2.colvintools.com/3DPrint-ELFOS.html) - The 7" display is recommended
* [ELFOS Code](https://github.com/elfren/RoseEngine_SpindleAndAxis) on GitHub
* [ELFOS V3 User Manual](https://mdfre2.colvintools.com/ELFOSv3/)
* [MDF Rose Engine Library](https://mdfre2.colvintools.com/)
