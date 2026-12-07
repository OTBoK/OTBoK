---
title: "Leadscrew"
permalink: /Leadscrew/
pmwiki: Main.Leadscrew
last_modified: 2026-11-17
---

## Overview

A **leadscrew** turns rotation into straight-line movement: turning the screw moves a nut along it, and the slide fixed to the nut moves with it. Most cross slides, [curvilinear slides](../CurvilinearSlide/) and other slides on ornamental turning machines are moved by a leadscrew, turned by a handwheel or a [stepper motor](../StepperMotor/).

<a id="PitchLeadStarts"></a>

### Pitch, Lead, and Starts

* **Pitch** - the distance from one thread to the next. Metric screws give it in mm; imperial screws give threads per inch (TPI) instead, so a 10 TPI screw has a pitch of 0.100".
* **Starts** - how many separate threads are wound side by side. Look at the end of the screw and count where threads begin: most screws have one, but two or four are common.
* **Lead** - how far one turn moves the nut:

<div class="indent" markdown="1">

**lead = pitch × starts**

</div>

A 10 TPI single-start screw moves 0.100" a turn - one turn of a [dial indicator](../DialIndicator/), which makes it easy to check. A metric screw with a 2 mm pitch and 4 starts (sold as "T8 × 8", common on 3D printers) moves 8 mm a turn - four times as far as a single-start screw of the same pitch.

* <span class="c-red">Count the starts before working out any settings.</span> A multi-start screw moves several times as far as you might expect from its pitch. When first trying a motor-driven slide, ask for a small move (0.010", or 0.25 mm) and measure it, before trusting a larger one.

Screws with more starts move the slide faster for each turn, but need more force to turn, and are easier to push round from the slide's end (back-drive) - so the cutting force can move the slide more easily.

### Kinds of Leadscrew

* **Acme** (imperial) and **trapezoidal** (metric) screws have a sliding nut. They are cheap and robust, but have some [backlash](../Backlash/); a split, spring-loaded "anti-backlash" nut takes up most of it.
* **Ball screws** have balls rolling between the screw and the nut. They have very little friction and backlash, but cost more, and are easily pushed round by the load.

<a id="Motor"></a>

### Driving a Leadscrew with a Motor

The controller needs to know how many pulses move the slide one unit - its **scale** (see [Stepper Motor: Scale](../StepperMotor/#Scale)):

<div class="indent" markdown="1">

**pulses per unit = pulses per motor turn × gear ratio ÷ lead**

</div>

For example, a motor with 20-tooth pulley driving a 120-tooth pulley on a 10 TPI single-start screw (lead 0.100"), with the stepper drive at 6,400 pulses per motor turn: 6,400 × 6 ÷ 0.100 = **384,000 pulses per inch**.

The tables below give the pulses for common screws driven directly (no gearing) at 6,400 pulses per motor turn. For gearing, multiply by the gear ratio; for a different drive setting, multiply by (that setting ÷ 6,400).

**Metric leadscrews**

<table class="grid"><tr><td> <span class="c-white"> <strong>Pitch</strong></span>
</td><td> <span class="c-white"> <strong>Starts</strong></span>
</td><td> <span class="c-white"> <strong>Lead</strong></span>
</td><td> <span class="c-white"> <strong>Pulses per mm</strong></span>
</td><td> <span class="c-white"> <strong>Pulses per inch</strong></span>
</td></tr><tr><td> 1 mm
</td><td> 1
</td><td> 1 mm
</td><td> 6,400.0
</td><td> 162,560
</td></tr><tr><td> 1 mm
</td><td> 2
</td><td> 2 mm
</td><td> 3,200.0
</td><td> 81,280
</td></tr><tr><td> 1 mm
</td><td> 4
</td><td> 4 mm
</td><td> 1,600.0
</td><td> 40,640
</td></tr><tr><td> 2 mm
</td><td> 1
</td><td> 2 mm
</td><td> 3,200.0
</td><td> 81,280
</td></tr><tr><td> 2 mm
</td><td> 2
</td><td> 4 mm
</td><td> 1,600.0
</td><td> 40,640
</td></tr><tr><td> 2 mm
</td><td> 4
</td><td> 8 mm
</td><td> 800.0
</td><td> 20,320
</td></tr><tr><td> 3 mm
</td><td> 1
</td><td> 3 mm
</td><td> 2,133.3
</td><td> 54,187
</td></tr><tr><td> 3 mm
</td><td> 2
</td><td> 6 mm
</td><td> 1,066.7
</td><td> 27,093
</td></tr><tr><td> 3 mm
</td><td> 4
</td><td> 12 mm
</td><td> 533.3
</td><td> 13,547
</td></tr><tr><td> 4 mm
</td><td> 1
</td><td> 4 mm
</td><td> 1,600.0
</td><td> 40,640
</td></tr><tr><td> 4 mm
</td><td> 2
</td><td> 8 mm
</td><td> 800.0
</td><td> 20,320
</td></tr><tr><td> 4 mm
</td><td> 4
</td><td> 16 mm
</td><td> 400.0
</td><td> 10,160
</td></tr></table>

**Imperial leadscrews**

<table class="grid"><tr><td> <span class="c-white"> <strong>TPI</strong></span>
</td><td> <span class="c-white"> <strong>Starts</strong></span>
</td><td> <span class="c-white"> <strong>Lead</strong></span>
</td><td> <span class="c-white"> <strong>Pulses per mm</strong></span>
</td><td> <span class="c-white"> <strong>Pulses per inch</strong></span>
</td></tr><tr><td> 5
</td><td> 1
</td><td> 0.2000"
</td><td> 1,259.8
</td><td> 32,000
</td></tr><tr><td> 8
</td><td> 1
</td><td> 0.1250"
</td><td> 2,015.7
</td><td> 51,200
</td></tr><tr><td> 10
</td><td> 1
</td><td> 0.1000"
</td><td> 2,519.7
</td><td> 64,000
</td></tr><tr><td> 16
</td><td> 1
</td><td> 0.0625"
</td><td> 4,031.5
</td><td> 102,400
</td></tr><tr><td> 20
</td><td> 1
</td><td> 0.0500"
</td><td> 5,039.4
</td><td> 128,000
</td></tr></table>

The controller never sends part of a pulse, but these numbers are used to work out the pulses for every distance (e.g. 1.25" × pulses per inch), so keep the decimals.

## More Information

#### Web Sites

* More information is available on Wikipedia at [Leadscrew](https://en.wikipedia.org/wiki/Leadscrew).
