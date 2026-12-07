---
title: "Pololu Tic"
permalink: /PololuTic/
pmwiki: Main.PololuTic
last_modified: 2024-02-05
---

## Overview

<figure class="frame right" style="width: 250px"><img alt="Pololu Tic 36v4" loading="lazy" src="../assets/images/wiki/PololuTic.png"/><figcaption><strong>Pololu Tic 36v4</strong></figcaption></figure>

The Pololu Tic 36v4 is an all-inclusive, very inexpensive, and simple way to get started with using stepper motors on a rose engine. Whilst it can only work with one stepper motor, it is a great way to move from hand-cranking the spindle to having the spindle driven by a motor.

As noted elsewhere, a stepper motor provides a nice way to drive the spindle at very low speeds and not lose torque. The Pololu Tic 36v4 makes the controls on this stepper motor match those seen on a traditional, variable speed lathe:

* Start/Stop
* Spindle Speed
* Spindle Direction

The implementation of this is quite simple, only requiring:

* Pololu Tic 36v4 stepper motor controller
* A way to control the speed. Usually a [rotary encoder](https://en.wikipedia.org/wiki/Rotary_encoder) is used.
* 24 VDC power supply

## Notes on making one

The documentation for building such a system, along with the components required is on the [MDF Rose Engine Library](https://mdfre2.colvintools.com/). The document is on the 2nd shelf, and it titled <cite>Control System for Spindle Stepper Motor</cite>.

## More Information

#### Web Sites

* [MDF Rose Engine Library](https://mdfre2.colvintools.com/)

>>>>>>>
