---
title: "Backlash"
permalink: /Backlash/
pmwiki: Main.Backlash
last_modified: 2026-11-17
---

## Overview

Backlash is a clearance or lost motion in a mechanism caused by gaps between the parts. There is a great Wikipedia article which explains it well, so I won't recreate that here.

Attempts should be made to reduce the backlash in your machine, especially on the cross slide. But you will not be able to remove all of it. Thusly, you will need to work around it when making your pieces.

There are these approaches which work well.

<table class="layout"><tr><td>
<h3> Option 1</h3>
<p>One option is to absorb the backlash outside the piece.  There are 4 steps here:
</p>
<ol><li>At the end of the cut, move the cutter out of the piece
</li><li>Move the cutter past the point where you want to start the next pass
</li><li>Move the cutter along the X axis into the position where the cutting can happen.  This will absorb backlash in the X axis of movement.
</li><li>Move the cutter along the Z axis into the position where the cutting will begin.  This will absorb backlash in the Z axis of movement.
</li></ol><p>If your machine has a great amount of backlash, movement on steps 2 and 4 may need to be greater.
</p></td><td>
<div class="img imgonly" style="margin-left: auto; margin-right: auto; width: 100; text-align: center;"> <img alt="" src="../assets/images/wiki/Backlash02.png"/></div>
</td></tr><tr><td>
<h3> Option 2</h3>
<p>This is another option used to absorb the backlash outside the piece.  There are 4 steps here:
</p>
<ol><li>At the end of the cut, move the cutter out of the piece
</li><li>Move the cutter past the point where you want to start the next pass
</li><li>Move the cutter along the Z axis into the position where the cutting will begin.  This will absorb backlash in the Z axis of movement.
</li><li>Move the cutter along the X axis into the position where the cutting can happen.  This will absorb backlash in the X axis of movement.
</li></ol><p>If your machine has a great amount of backlash, movement on steps 2 and 3 may need to be greater.
</p></td><td>
<div class="img imgonly" style="margin-left: auto; margin-right: auto; width: 100; text-align: center;"> <img alt="" src="../assets/images/wiki/Backlash01.png"/></div>
</td></tr><tr><td>
<h3> Option 3</h3>
<p>The third option is to absorb the backlash in a waste block.  There are 3 steps here:
</p>
<ol><li>At the end of the cut, move the cutter out of the piece
</li><li>Move the cutter so that the cutting will start in the waste block
</li><li>Move the cutter along the X axis into the position where the cutting will begin.  This will absorb backlash in the X axis of movement.
</li></ol><p>Note:  The movement of the cutter in the waste block will  will absorb backlash in the Z axis of movement.
</p>
<p>If your machine has a great amount of backlash, movement on step 2 may need to be greater.
</p></td><td>
<div class="img imgonly" style="margin-left: auto; margin-right: auto; width: 100; text-align: center;"> <img alt="" src="../assets/images/wiki/Backlash03.png"/></div>
</td></tr></table>

<a id="Compensation"></a>

### Backlash Compensation on Motor-Driven Slides

Where a slide is driven by a [stepper motor](../StepperMotor/), the controller can make up for the backlash itself. This is called **backlash compensation**: each time the slide changes direction, the controller first turns the motor an extra amount - the backlash - before the move begins. The slack is taken up straight away, and the slide moves as if it were not there. [LinuxCNC](../LinuxCNC/), for example, has a backlash setting for each axis.

This matters a great deal on a [rose engine](../RoseEngineLathe/) driven by motors. When using a software-defined rosette, rocking or pumping reverses the slide twice for every lobe, so a 12-lobe pattern reverses it 24 times each turn. Without compensation, each lobe is cut slightly flat on one side, and the waves come out uneven.

<table class="layout"><tr><td>
<div class="img imgonly"> <img alt="" src="../assets/images/wiki/HoltzA12_NoBacklash.jpeg" width="250px"/></div>
</td><td>
<div class="img imgonly"> <img alt="" src="../assets/images/wiki/HoltzA12_BacklashSet.jpeg" width="250px"/></div>
</td></tr><tr><td>
<p><strong>No compensation</strong>
</p></td><td>
<p><strong>Backlash compensation set</strong>
</p></td></tr></table>

The same Holtzapffel A-12 pattern, drawn on a [paper chuck](../PaperChuck/) by the same program, rocking the cross slide. On the left, the waves at the left and top are flattened and uneven; on the right, they are even and smooth.

#### Measuring the backlash

1. Fit a [dial indicator](../DialIndicator/) against the slide itself (not the leadscrew or the motor).
2. Move the slide a little in one direction, so the slack is all taken up that way.
3. Zero the dial indicator.
4. Move the slide back the other way in small steps, and note how far the controller has moved when the dial indicator first moves. That is the backlash.
5. Repeat a few times, and at a few places along the slide, and use the average. A worn screw often has more backlash where it is used most.

#### Setting it

Enter the measured value as the axis's backlash. A little less than the measured value is better than too much: too much makes the slide jump at each reversal, which leaves a small step in the cut.

Backlash matters most for small, fine patterns, where the slack is a large part of each wave.

#### What compensation cannot fix

* **It is a fixed amount.** If the backlash varies along the slide (a worn screw), it is only right in part of it.
* **It only acts when the motor reverses.** If the cutting force pushes the slide back and forth within the slack, the slack is still there. Snug gibs, or a light, steady load (a weight or spring) holding the slide one way, help with this.
* **Flex is not backlash.** Flex in the slide or its mount, or a stretching belt, shows on the dial indicator like backlash, but changes with the load.

So compensation does not replace reducing the backlash first, as described at the top of this page.

## More Information

#### Web Sites

* [Backlash in Lead Screws: What It is and What to do About It](https://liutaiomottola.com/Tools/Backlash.htm)
* LinuxCNC's [INI configuration](https://linuxcnc.org/docs/html/config/ini-config.html) (the BACKLASH setting of each joint)
