---
title: "LinuxCNC"
permalink: /LinuxCNC/
pmwiki: Main.LinuxCNC
last_modified: 2026-12-07
---

## Overview

<figure class="frame right" style="width: 200px"><a href="../assets/images/wiki/linuxcnc_logo.png"><img alt="" loading="lazy" src="../assets/images/wiki/linuxcnc_logo.png"/></a></figure>

[LinuxCNC](http://linuxcnc.org) is a cost-effective system for controlling and coordinating complex movement of devices on an ornamental turner's machine. For example, it can easily coordinate the simultaneous movements of:

1. rotation of the spindle,
2. rotation of the rosettes (separately from the spindle),
3. movement of the cutter attached to a curvilinear slide (along the Z axis), and
4. change to the amplitude adjuster's amplitude percentage.

Whilst it runs on off-the-shelf computer hardware, it must use a [real-time operating system](https://en.wikipedia.org/wiki/Real-time_operating_system) (RTOS), and Linux is the chosen option due to its stability and cost. The computer running LinuxCNC on a RTOS is dedicated to the task of running the machine operations (and cannot also be used for web browsing, reading email, etc.).

The pre-built and pre-configured downloads of LinuxCNC run on [Debian](https://en.wikipedia.org/wiki/Debian) Linux. It runs well on the [Raspberry Pi](https://en.wikipedia.org/wiki/Raspberry_Pi) 5 single-board computer.

### How LinuxCNC Came About

LinuxCNC was developed by the U.S. [National Institute of Standards and Technology](https://www.nist.gov/) as a product then called the Enhanced Machine Controller (EMC) at the time. Their idea was documented in the 01 November 2000 paper, "[Use of Open Source Distribution for a Machine Tool Controller](https://www.nist.gov/publications/use-open-source-distribution-machine-tool-controller)". It was designed to

<div class="indent" markdown="1">

*... develop an open architecture controller for machine tools, shifting the focus of controller competition from proprietary hardware to software that runs on widely accepted platforms.*

</div>

The work products of US federal government employees are required to be in the public domain, so the resulting software and the report about it were duly published, including on the Internet.

At some point, the product was transferred to "industry", and is now overseen by a board of directors who coordinate changes to the [open-source software](https://en.wikipedia.org/wiki/Open-source_software) project.

There is a more detailed history of LinuxCNC on Wikipedia (including how the name was changed from EMC to LinuxCNC), and at the LinuxCNC.org website.

## How LinuxCNC Came Into Ornamental Turning

<figure class="frame right" style="width: 200px"><a href="../assets/images/wiki/XZStage.png"><img alt="XY Stage" loading="lazy" src="../assets/images/wiki/XZStage.png"/></a><figcaption><strong>XY Stage</strong></figcaption></figure>

Both [Bill Ooms](https://www.billooms.com/gallery.html) and [Dewey Garrett](http://deweygarrett.com) used LinuxCNC in their ornamental turning machines, though they have taken different approaches.

* Bill mounted a [Quick Change Tool Post](../QuickChangeToolPost/) (QCTP) to his X-Y stage, and that is used to hold the cutting frame which is moved along the X or Z axes (or both). The object is held on a midi-lathe.
* Dewey used his X-Y stage as the headstock, moving the object around whist the cutting frame remains fixed. (Dewey has stated that he would take Bill's approach if he did it over).

Bill provided his designs for his Computerized Ornamental Lathe (COrnLathe™) at [his web site](https://www.billooms.com/cornlathe/index.html).

Bill's design visualization software is not a part of the LinuxCNC system, but can be used to produce the gCode needed to produce systems on LinuxCNC. The visualization software runs on an Apple Mac is available on GitHub ([billooms / COrnLathe](https://github.com/billooms/COrnLathe)), and has been ported to run on Windows by Jeff Hank ([JeffHank1 / COrnLathe-for-Windows](https://github.com/JeffHank1/COrnLathe-for-Windows)).

## Rosetta - LinuxCNC Set Up for the Rose Engine

[Rosetta](../Rosetta/) is a rose engine implementation of LinuxCNC: LinuxCNC already set up for ornamental turning, running on a Raspberry Pi 5 with a Mesa 7i92 FPGA card and StepperOnline DM542T stepper drives. It was developed by ornamental turners Rich Colvin and Chuck Peplinski.

Underneath, it is standard LinuxCNC - the same AXIS screen, the same G-code and the same real-time motion control - so everything on this page still applies. What Rosetta adds is the part that is otherwise left to each builder:

* **Setup** - an installer prepares the Raspberry Pi and the FPGA card, and Rosetta writes LinuxCNC's configuration files itself, so there is no PnCconf run or hand-editing of the .ini file.
* **Settings** - a settings program for choosing which device is on which motor, tuning the motors, and adding accessories (limit switches, an emergency stop button, a signal tower). Changing them later doesn't mean editing files.
* **Everyday work without G-code** - a panel beside the AXIS screen for indexing, synchronized movement of several axes, and threading.
* **Design programs** - a Rosette Designer and a Geometric Chuck Designer, which draw the pattern on the screen and write the G-code to cut it.
* **Updates** - new versions are installed from the Applications menu.

See the [Rosetta](../Rosetta/) page for its features, and the [Rosetta web site](https://rosetta.colvintools.com/) for its manuals.

## Notes on building a LinuxCNC system

The [LinuxCNC web site](https://linuxcnc.org/) provides some great resources for anyone to use:

* User and technical [manuals](https://linuxcnc.org/docs/) (the PDF versions are recommended)
* Pre-built and pre-configured [downloads](https://linuxcnc.org/downloads/)

This is really not for the faint of heart, and a good IT or electrical engineering background is very helpful (necessary?).

If you would rather not build and configure it yourself, [Rosetta](#rosetta---linuxcnc-set-up-for-the-rose-engine) (above) does this part for you.

### The Hardware Stuff

To connect the stepper motor drivers (e.g., StepperOnline DM542T) to the computer, a [field-programmable gate array](https://en.wikipedia.org/wiki/Field-programmable_gate_array) (FPGA) board is needed. [Mesa Electronics](https://mesanet.com/) is the primary company providing the interface cards which most people use. There are a number of types:

* those which attach to personal computers (PCs)
  * FPGA board installed into a PC,
  * FPGA board attached to the PC's parallel port (if you can find an old PC with a 25-pin parallel printer port),
* those which attach to Raspberry Pis
  * FPGA board attached directly to the Raspberry Pi (AKA, a "top hat"), or
* FPGA boards which connect to the computer (either a PC or a Raspberry Pi) via an Ethernet connection.

If you choose the Ethernet-connected FPGA board, the computer and the FPGA board cannot be connected directly using an off-the-shelf Ethernet cable. You will need to connect it to the computer via:

* a network switch, or
* a [Ethernet crossover cable](https://en.wikipedia.org/wiki/Ethernet_crossover_cable)

Generally, the Mesa board needs a break-out board (or two), and the drivers are connected to the break-out boards. A typical configuration is shown below.

<figure class="frame left"><img alt="Typical LinuxCNC components" loading="lazy" src="../assets/images/wiki/LinuxCNC_BasicSystem.png"/><figcaption><strong>Typical LinuxCNC components</strong></figcaption></figure>

### The Software Stuff

Once the pieces are connected and the LinuxCNC image is installed, the FPGA card needs to be configured. This maps logical channels to the I/O pins on the card. For Mesa's FPGA cards, the **mesaflash** application is used to do this.

Once the channels are setup, they need to be mapped to axes. The LinuxCNC **PnCconf** program can get you started with that, but you will need to modify the .ini file afterwards. Pay particular attention the timings (e.g., the pulses / movement as configured on the drivers).

Programs for LinuxCNC are written in G-code - see [G-code for Ornamental Turning](../GcodeForOrnamentalTurning/) for the ideas that matter most for ornamental work (working from where the cutter starts, cutting curves, and inverse time feed).

### Customization

At this point, your system will work, but you may want to customize it. That is certainly doable and the programming documentation is provided with the LinuxCNC documentation set.
