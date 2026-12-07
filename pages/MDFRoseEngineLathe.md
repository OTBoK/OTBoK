---
title: "MDF Rose Engine Lathe"
permalink: /MDFRoseEngineLathe/
pmwiki: Main.MDFRoseEngineLathe
last_modified: 2024-02-11
---

## Overview

<div class="figure-stack right" style="width: 250px"><figure class="frame stacked"><a href="../assets/images/wiki/MDFRoseEngine.jpeg"><img alt="MDF Rose Engine Lathe" loading="lazy" src="../assets/images/wiki/MDFRoseEngine.jpeg"/></a><figcaption><strong>MDF Rose Engine Lathe</strong></figcaption></figure><figure class="frame stacked"><a href="../assets/images/wiki/MDFRoseEngine1.jpg"><img alt="Outboard side, showing the drive" loading="lazy" src="../assets/images/wiki/MDFRoseEngine1.jpg"/></a><figcaption><strong>Outboard side, showing the drive</strong></figcaption></figure><figure class="frame stacked"><a href="../assets/images/wiki/MDF-RE-2.png"><img alt="MDF Rose Engine Lathe 2.0" loading="lazy" src="../assets/images/wiki/MDF-RE-2.png"/></a><figcaption><strong>MDF Rose Engine Lathe 2.0</strong></figcaption></figure><figure class="frame stacked"><a href="../assets/images/wiki/MDFRoseEngine2.jpg"><img alt="Stepper Motor Drive on the MDF Rose Engine Lathe" loading="lazy" src="../assets/images/wiki/MDFRoseEngine2.jpg"/></a><figcaption><strong>Stepper Motor Drive on the<br/>MDF Rose Engine Lathe</strong></figcaption></figure></div>

In 2007, Jon Magill designed a [Rose Engine lathe using half (½) a single sheet (4 ft. x 4 ft. x ¾ in. sheet) of medium density fiberboard (MDF)](http://www.rogueturner.com/root/MDF_Rose_Engine.html).

An update to the original design, known as the **MDF Rose Engine Lathe 2.0**, was published in 2020. The designs, along with a number of other user manuals, are all available at the [MDF Rose Engine Lathe 2.0 Library](https://mdfre2.colvintools.com/) ([https://mdfre2.colvintools.com](https://mdfre2.colvintools.com/)).

The MDF Rose Engine is oftentimes how people get started in this craft / hobby. This machine may look pretty basic, but don't be fooled. There are some very awesome aspects to this machine.

<figure class="frame left" style="width: 250px"><a href="../assets/images/wiki/TwinRosettes.png"><img alt="Two Rosettes" loading="lazy" src="../assets/images/wiki/TwinRosettes.png"/></a><figcaption><strong>Two Rosettes</strong></figcaption></figure>

Two rosettes can be mounted onto the headstock for driving motion. These rosettes can be used together for forming a complex form (i.e., one [rubber](../Rubber/) can be disengaged whilst the other is engaged). The picture to the right shows how, as the two rosettes (one red; the other blue) rotate together, the rosette driving the cutting will change from the blue rosette to the red rosette, and back. Every revolution will engage the blue rosette twice, for about 20° of the rotation each time.

These rosettes can also be phased relative to each other. Using the picture to the right again, the red rosette has 36 lobes, so rotating it 5° relative to the blue rosette would produce a wave-like pattern. This is a feature that I've only seen on this machine. The typical approach is that many rosettes are secured together as a barrel, and all are rotated together, not relative to one another.

There are many of these machines in use, and thusly, there is also a huge user community driving constant innovation.

The machine was initially designed for rocking motion, but a number of great approaches have been implemented for adding pumping motion -- whilst using the same rosettes. (Typically, pumping is implemented using the face of the rosette, not the edge.)

<figure class="frame left" style="width: 150px"><a href="../assets/images/wiki/MDFRoseEngine-HandCrank.jpeg"><img alt="Hand Crank" loading="lazy" src="../assets/images/wiki/MDFRoseEngine-HandCrank.jpeg"/></a><figcaption><strong>Hand Crank</strong></figcaption></figure>

The machine was also designed to have the object be rotated by a hand crank (the little black handle in the picture to the left). This works acceptably and does allow for slow rotation which can be useful during the final passes; however after a while it can get a bit tedious.

At the 2018 [Ornamental Turners International](http://ornamentalturners.com) Symposium, three different demonstrators showed their MDF Rose Engines, and all three showed how they had modified their machines to use stepper motors and a very sophisticated drive mechanism based on the [Teensy Microcontroller](../TeensyMicrocontroller/) (a variation of the [Arduino controller](https://www.arduino.cc)).

This provides for spindle rotation using a motor which has a wide range of rotational speeds, and slower speeds don't sacrifice torque, as is seen with variable frequency drives. My machine will run as slow as 4 minutes / revolution (yes, that is "mpr", not "rpm").

If you are thinking of going this route, check the [MDF Rose Engine Lathe 2.0 Library](https://mdfre2.colvintools.com/). There is a manual there, "Instructions for Building Stepper Controls System" with directions for building one. And [Colvin Tools](https://www.ColvinTools.com) can provide you parts.

**Interesting side note:** Since converting my MDF rose engine lathe to use stepper motors, the quality of my cuts have gotten significantly better (i.e., smoother). My supposition is that this is due to the more even, steady rotation of the spindle.

Jon discusses stepper motors in the video below from the 2018 [Ornamental Turners International](http://ornamentalturners.com) Symposium.

<figure class="frame left" style="width: 400px"><img alt="ELFOS v3 Splash Screen" loading="lazy" src="../assets/images/wiki/Splash_RE2.jpg"/><figcaption><strong>ELFOS v3 Splash Screen</strong></figcaption></figure>

There are a number of approaches for controlling the stepper motors, and these are outlined in the [Automation](../Automation/) page.

One of note is the [ELFOS](../ELFOS/) system which is programmed to make this system a great tool for the artist. **<cite>Fear not though</cite>:** the complete user manual for this system is online at the [MDF Rose Ehgine Lathe 2.0 Library](http://mdfre2.colvintools.com/), and includes a whole host of information on how to use the system to achieve the desired artistic effects. The programming efforts for this are come from Edward French, an awesome programmer who is posting his efforts on [GitHub](https://github.com/) in the [RoseEngine\_SpindleAndAxis project](https://github.com/elfren/RoseEngine_SpindleAndAxis).

Similar drive mechanisms have been used for implementing a leadscrew. This leadscrew movement can then be used to implement a [curvilinear slide](../CurvilinearSlide/) type of movement.

On the forum for the [Ornamental Turners International (OTI)](http://ornamentalturners.com), George Balock noted in the [MDF Rose Engine section](http://ornamentalturners.com/forums/index.php?forums/the-mdf-rose-engine.22/) that he was able to acquire rosettes from Wade at [Mandala Rose Works](http://www.mandalaroseworks.com) which were created especially for the MDF rose engine, including the phasing holes and hold-down screws. Please note however, that the rosettes I have from Mandala Rose Works are ¼ in. thick (vs. the ones provided by Jon Magill which are ½ in. thick). This is probably not an issue when using these rosettes for rocking; however, the ½ in. thick ones are needed if pumping is to implemented on the machine.

## Usage Notes

The
[User Manual](https://mdfre2.colvintools.com/Documents/MDF%20RE%202.0%20-%20User%20Manual.pdf)
is available on-line.

## Notes on making one

The [MDF Rose Engine 2.0 Library](https://mdfre2.colvintools.com) provides manuals which describe the details for building one. The key manuals are:

* **MDF Rose Engine Lathe 2.0 with Stepper Motor Drive**
  * [Volume 1: Instructions for Building Base & Headstock](https://mdfre2.colvintools.com/Documents/MDF%20RE%202.0%20-%20Instructions,%20Case.pdf)
  * [Volume 2: Machined Parts](https://mdfre2.colvintools.com/Documents/MDF%20RE%202.0%20-%20Instructions,%20Machined.pdf)
  * [3-D Printed Parts](https://mdfre2.colvintools.com/Documents/MDF%20RE%202.0%20-%20Instructions,%20Machined.pdf)

It is recommended that a new machine be built with [amplitude adjusters](../AmplitudeAdjuster/) from the get-go. These are quite useful.

Automation of the spindle drive is also needed. The manuals for the known approaches for this are:

* **Spindle-only drive**
  * Control System for Spindle Stepper Motor Drive - [Instructions for Building](https://mdfre2.colvintools.com/Documents/MDF%20RE%202.0%20-%20Instructions,%20Control%20System%20-%20Spindle%20Stepper%20Motor.pdf)
* **[ELFOS](../ELFOS/) Control System for Multiple Stepper Motors**
  * [Volume 1, Part 1: General Instructions and Bill of Materials](https://mdfre2.colvintools.com/Documents/MDF%20RE%202.0%20-%20Instructions,%20Control%20System%20-%20Multiple%20Stepper%20Motors,%20pt%201.pdf)
  * [Volume 1, Part 2: MDF Case](https://mdfre2.colvintools.com/Documents/MDF%20RE%202.0%20-%20Instructions,%20Control%20System%20-%20Multiple%20Stepper%20Motors,%20pt%202.pdf)
  * [Volume 1, Part 3: Electronics](https://mdfre2.colvintools.com/Documents/MDF%20RE%202.0%20-%20Instructions,%20Control%20System%20-%20Multiple%20Stepper%20Motors,%20pt%203.pdf)
  * [Volume 2: Instructions for Upgrading](https://mdfre2.colvintools.com/MSMCS-Upgrading.html)

Some additional information is available about this machine on the [Rose Engine Approaches](../ApproachesForImplementingTheRoseEngineLathesMovement/) page.

## Notes on making parts for one

The [MDF Rose Engine 2.0 Library](https://mdfre2.colvintools.com) provides manuals which describe the details for building one. The key manuals are:

* **MDF Rose Engine Lathe 2.0 with Stepper Motor Drive**
  * [Jigs, Fixtures, & Add-ons, Volume 1](https://mdfre2.colvintools.com/Documents/MDF%20RE%202.0%20-%20Instructions,%20Jigs,%20Fixtures,%20and%20Add-Ons%20-%20Vol%201.pdf)
    * Amplitude Adjusters
    * Rosette Phaser/Multiplier
  * [Jigs, Fixtures, & Add-ons, Volume 2](https://mdfre2.colvintools.com/Documents/MDF%20RE%202.0%20-%20Instructions,%20Jigs,%20Fixtures,%20and%20Add-Ons%20-%20Vol%202.pdf)
    * Curvilinear Slide
  * [Jigs, Fixtures, & Add-ons, Volume 3](https://mdfre2.colvintools.com/Documents/MDF%20RE%202.0%20-%20Instructions,%20Jigs,%20Fixtures,%20and%20Add-Ons%20-%20Vol%203.pdf)
    * Spherical Slide

The [User Manual](https://mdfre2.colvintools.com/Documents/MDF%20RE%202.0%20-%20User%20Manual.pdf) also has documentation about the standards around which the machine is designed. This can be useful if you want to design your own parts.

## More Information

#### Published Articles

* **Amplitude Adjuster for an MDF Rose Engine**, by Rich Colvin. [Ornamental Turners International](https://ornamentalturners.org) Newsletter, Volume 26, No. 2 - Winter, 2019, pg. 23
* **Build an Overhead Drive**, by Jon Magill. [**American Association of Woodturners**](https://woodturner.org/)' "American Woodturner", Spring 2008, Vol 23, #1, pg 30
* **The Cutting Edge of OT**, by Jon Magill. [**American Association of Woodturners**](https://woodturner.org/)' "American Woodturner", Spring 2008, Vol 23, #1, pg 30
* **Cutting Through the Layers**, by Jon Magill. [**American Association of Woodturners**](https://woodturner.org/)' "American Woodturner", Spring 2008, Vol 23, #2, pg 55
* **It's a Small World**, by Jon Magill. [**American Association of Woodturners**](https://woodturner.org/)' "American Woodturner", Spring 2007, Vol 22, #1, pg 40
* **Ornamental Obsessions - Slightly Eccentric**, by Jon Magill. [**American Association of Woodturners**](https://woodturner.org/)' "American Woodturner", Fall 2009, Vol 24, #3, pg 60
* **Ornamental Snowflakes**, by Jon Magill. [**American Association of Woodturners**](https://woodturner.org/)' "American Woodturner", Winter 2008, Vol 23, #4, pg 34
* **Phasing Fundamentals**, by Jon Magill. [**American Association of Woodturners**](https://woodturner.org/)' "American Woodturner", Fall 2008, Vol 23, #3, pg 62
* **Rose-Engine Turning**, by Jon Magill. [**American Association of Woodturners**](https://woodturner.org/)' "American Woodturner", Spring 2007, Vol 22, #1, pg 46
* **What is Old is New Again: A History of Contemporary Ornamental Turning**, by Jon Magill. [**American Association of Woodturners**](https://woodturner.org/)' "American Woodturner", February 2016, Vol 31, #1, pg 38

#### Web Sites

* [3D-printable Enclosure for 4.3" Nextion Display](https://github.com/elfren/RoseEngine_SpindleAndAxis/tree/master/Nextion/Enclosure_43)
* [3D-printable Enclosure for 7" Nextion Display](https://github.com/elfren/RoseEngine_SpindleAndAxis/tree/master/Nextion/Enclosure_7i) - The 7" display is recommended
* [ELFOS Code](https://github.com/elfren/RoseEngine_SpindleAndAxis) on GitHub
* [ELFOS V3 User Manual](https://mdfre2.colvintools.com/MSMCSv3/MSMCS.html)
* [MDF Rose Engine 2.0 Library](https://mdfre2.colvintools.com/)

#### Presentations

* [MDF Rose Engine Basics](https://youtu.be/7ZbmZcaUt8I) (YouTube video) by Jon Magill.
* [MDF Rose Engine Pumping Mechanism](https://youtu.be/U5fZyzOB8KY) (YouTube video) by Pat Miller.
* [**Ornamental Turning on an MDF Rose Engine**](https://www.youtube.com/playlist?list=PL9WeBVI2Iby7bLcExxk72PWR_7lC9pFkR) (YouTube playlist) by Rich Colvin.
  * Original MDF Rose Engine Lathe
    * [MDF Rose Engine Lathe : #1 - Overview](https://youtu.be/C5BznZjSxWY)
    * [MDF Rose Engine Lathe : #2 - Paper Chuck](https://youtu.be/nvmYMLtDo8E)
    * [MDF Rose Engine Lathe : #3 - Amplitude Adjuster](https://youtu.be/VDwb5xCJsiE)
    * [MDF Rose Engine Lathe : #4 - Indexing](https://youtu.be/MZvOOm4ek7Q)
    * [MDF Rose Engine Lathe : #7 - Overhead drive](https://youtu.be/3kp1XbyYb8g)
    * [MDF Rose Engine Lathe : #9 - Fading](https://youtu.be/jGw18zy0ANk)
  * MDF Rose Engine Lathe 2.0
    * [MDF Rose Engine Lathe 2.0 - Introduction](https://youtu.be/K8qSV7ek43Q)
    * [MDF Rose Engine Lathe 2.0 - Amplitude Adjuster](https://youtu.be/FVUz0gzdZBw)
    * [MDF Rose Engine Lathe 2.0 - Controls Options](https://youtu.be/5mrs095Qv6w)
      * [MDF Rose Engine Lathe 2.0 - Upgrading the Control System for Multiple Stepper Motors](https://youtu.be/fy9_zjuLy-s)
    * [MDF Rose Engine Lathe 2.0 - Overhead Drive](https://youtu.be/y0hXr5AQ8LY)
    * [MDF Rose Engine Lathe 2.0 - Rosette Phaser / Multiplier](https://youtu.be/fbBeYa45JPg)
* [Rose Engine meets Spirograph](https://youtu.be/V-wPa-os6PY) (YouTube video) by Pat Miller.
* [Woodturning a box lid on the MDF rose engine using the @coolhammerman off-center chuck](https://youtu.be/Cj7OR2LpS9I) (YouTube video) by Q Branch Woodworks (Brad Bond).
