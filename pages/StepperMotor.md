---
title: "Stepper Motor"
permalink: /StepperMotor/
pmwiki: Main.StepperMotor
last_modified: 2026-11-17
---

## Overview

Stepper Motors are useful for ornamental turning lathes when you need:

1. accurate positioning (e.g., for indexing operations), or
2. to move something at very slow speeds.

The first use case is a key part of the controls for the MDF Rose Engine Lathe 2.0. In particular, it is key for:

1. Indexing and
2. Synchronizing movement of an linear slide with the spindle.

The second use case, moving something at very slow speeds, is the primary purpose for using stepper motors in ornamental turning. Turning a spindle at a very slow speed can be achieved using a number of methods, and the ones historically pursued are outlined below.

<table class="layout"><tr><td>
<p> 
</p></td><td>
<p><strong>Geared Motor</strong>
</p></td><td>
<p>With this approach, a gearing mechanism is used to slow the speed of the motor to some rate appropriate for the use.
</p>
<p>In some cases, this is combined with a speed mechanism
</p>
<ul><li>for DC motors, this is typically a potentiometer to reduce the voltage
</li><li>for AC motors, a VFD used to reduce the AC frequency.
</li></ul><p><strong><cite>Downside</cite>:</strong> In either case, as the speed is reduced, the delivered torque is also reduced. At a certain point, there is not enough torque to sustain the operation.
</p>
<p>One good example of geared motor is the rotisserie (AKA, rotary spit) used on gas grills. I have seen examples of using this approach on a number of rose engine lathes. This is how my first machine was driven.
</p></td></tr><tr><td>
<p> 
</p></td><td>
<p><strong><a href="https://en.wikipedia.org/wiki/Variable-frequency_drive">Variable Frequency Drive</a> (VFD)</strong>
</p></td><td>
<p>With this approach, an AC motor is used, and a VFD is used to change the frequency of the motor's incoming power. For example, in the USA, the power coming into your house is 60 Hz.
</p>
<figure class="frame right" style="width: 150px"><a href="../assets/images/wiki/VFD.png"><img alt="VFD on a PowerMatic Lathe" loading="lazy" src="../assets/images/wiki/VFD.png"/></a><figcaption><strong>VFD on a PowerMatic Lathe</strong></figcaption></figure>
<ul><li>If the frequency is increased, the motor turns faster.
</li><li>If the frequency is decreased, the motor turns slower.
</li></ul><p><strong><cite>Downside #1</cite>:</strong> As the speed is reduced, the delivered torque is also reduced. At a certain point, there is not enough torque to sustain the operation.
</p>
<p><strong><cite>Downside #2</cite>:</strong> As the speed is reduced, the ability to cool the motor is often also reduced. Many motors have built in fans which depend on a certain speed to deliver adequate air volume. When spinning substantially slower, there is not sufficient volume of air.
</p>
<p>One good example of motor using a VFD is the spindle drive on your "traditional" lathe. My PowerMatic lathe has such an option. But, it can only be used down to a certain speed. Often times, this is around 75 RPM which is far too fast for a rose engine lathe.
</p>
<p>Another example is the speed control available for routers and other fixed speed tools. Rockler sells one, item number 25278.
</p></td></tr><tr><td>
<p> 
</p></td><td>
<p><strong>Stepper motor</strong>
</p></td><td>
<p>Stepper motors are great for spindle rotation on the rose engine lathe, and for other uses such as linear movement (e.g., a <a href="../CurvilinearSlide/">curvilinear slide</a>).
</p>
<p>Stepper motors can run very slowly: I have designed implementations which deliver speeds at 4 to 5 minutes per revolution. And, at this speed there is no loss of torque.
</p>
<figure class="frame right" style="width: 150px"><a href="../assets/images/wiki/PololuTic-2.png"><img alt="Pololu Tic" loading="lazy" src="../assets/images/wiki/PololuTic-2.png"/></a><figcaption><strong>Pololu Tic</strong></figcaption></figure>
<p>The retention of torque is a very key aspect as it allows the turner to achieve great results in their cuts on the rose engine lathe. Many report that they are far better than were ever achieved using hand-cranked operations.
</p>
<p><strong><cite>Downside</cite>:</strong> The key downside to using stepper motors is that they require a bit more knowledge to setup. Controllers like the Pololu Tic 36v4 are available at a reasonable cost and are easy to hook up. Tuning them can be an endeavor, but is not terribly painful. (The instructions in <a href="https://mdfre2.colvintools.com/Documents/MDF%20RE%202.0%20-%20Instructions,%20Control%20System%20-%20Spindle%20Stepper%20Motor.pdf">this document</a> outline the approach used for the MDF Rose Engine Lathe 2.0. ) But once it is setup, it works wonderfully!
</p>
<p>The MDF Rose Engine Lathe 2.0 is designed to use stepper motors, and the controls are already developed for you.
</p></td></tr></table>

<a id="HowItWorks"></a>

## How it works

A stepper motor turns in small, equal steps. Most stepper motors used on ornamental turning machines take 200 full steps for one turn (1.8° each).

The motor is run by a **stepper drive** (also called a driver), which takes two signals from a **controller**:

* **Step** - each pulse moves the motor one step.
* **Direction** - which way to step.

The controller might be a computer running LinuxCNC (as in Rosetta), a small board such as an Arduino or a Pololu Tic, or a ready-made unit. How far the motor turns is set by how many pulses are sent; how fast it turns is set by how quickly they are sent.

Most stepper motors run **open loop**: nothing checks that the motor actually moved. If it is asked to go too fast, or the load is too great, it **loses steps** (or stalls) and from then on is out of position - without any warning. For indexing work, a lost step means a pattern that does not line up.

<a id="Microstepping"></a>

## Usage Notes: Microstepping and Speed

### Microsteps

Almost all modern drives can split each full step into smaller **microsteps**. The drive's switches set how many pulses make one turn of the motor - for example:

<table class="grid"><tr><td> <strong>Microsteps per full step</strong>
</td><td> 1 (full step)
</td><td> 2
</td><td> 8
</td><td> 16
</td><td> 32
</td><td> 64
</td></tr><tr><td> <strong>Pulses per motor turn</strong>
</td><td> 200
</td><td> 400
</td><td> 1,600
</td><td> 3,200
</td><td> 6,400
</td><td> 12,800
</td></tr></table>

More microsteps make the motor run **smoother and quieter**, especially at slow speeds. At full step, a slowly turning spindle moves in a series of small jerks and can vibrate (resonate); with microstepping the steps are so small that the motion is smooth. For a rose engine, where the work turns very slowly, this matters.

More microsteps do **not** make the motor proportionally more accurate. The force holding the motor at each microstep is small (at 32 microsteps per full step, only about 5% of the motor's holding torque), so a little friction or load can leave the motor a few microsteps away from where it was sent. Microstepping gives smoothness; the accuracy of a full step stays about the same.

<a id="Scale"></a>

### Scale (pulses per unit)

The controller needs to know how many pulses move the axis one unit - one inch (or mm), one degree, or one revolution. This is usually called the **scale** (or "steps per unit"):

**Scale** = pulses per motor turn × motor turns per unit

**Examples:**

* A cross slide with a 10 turns-per-inch screw, driven through 20 : 120 tooth pulleys (6 : 1), with the drive at 6,400 pulses per turn: 6,400 × 6 × 10 = **384,000 pulses per inch**.
* A spindle driven through 12 : 108 tooth pulleys (9 : 1), with the drive at 6,400 pulses per turn: 6,400 × 9 = **57,600 pulses per revolution** (160 pulses per degree).

If the drive's microstep switches are changed, the scale must be changed to match - otherwise every move is the wrong size.

### Microsteps against top speed

Every pulse has to be sent, so the faster an axis moves, the more pulses each second:

Pulses per second = speed × scale

Top speed = most pulses per second ÷ scale

The most pulses per second is set by the slowest link:

* **The controller** - how fast it can send pulses. This varies widely: a small board such as a Pololu Tic sends up to 50,000 a second; LinuxCNC with a parallel port often manages 10,000 to 50,000; LinuxCNC with a Mesa FPGA card can send millions.
* **The drive** - each drive has a fastest input it accepts, and needs each pulse to last a minimum time. A StepperOnline DM542T, for example, accepts up to 200,000 pulses a second.
* **The motor** - a stepper motor's torque falls as it turns faster. Many motors give little useful torque above about 600 to 1,000 rpm (less with a low supply voltage). Past that, it loses steps or stalls, however fast the pulses arrive.

For the cross slide example above (6 : 1 pulleys, 10 turns per inch):

<table class="grid"><tr><td rowspan="2"> <strong>Pulses per motor turn</strong>
</td><td rowspan="2"> <strong>Scale</strong> <br class="clearboth"/>
<p>(pulses per inch)
</p></td><td colspan="4"> <strong>Top speed</strong>
</td></tr><tr><td> 20,000
</td><td> 50,000
</td><td> 200,000
</td><td> pulses / sec
</td></tr><tr><td> 800
</td><td> 48,000
</td><td> 0.42
</td><td> 1.04
</td><td> 4.17
</td><td> in/sec
</td></tr><tr><td> 1,600
</td><td> 96,000
</td><td> 0.21
</td><td> 0.52
</td><td> 2.08
</td><td> in/sec
</td></tr><tr><td> 3,200
</td><td> 192,000
</td><td> 0.10
</td><td> 0.26
</td><td> 1.04
</td><td> in/sec
</td></tr><tr><td> 6,400
</td><td> 384,000
</td><td> 0.05
</td><td> 0.13
</td><td> 0.52
</td><td> in/sec
</td></tr><tr><td> 12,800
</td><td> 768,000
</td><td> 0.03
</td><td> 0.07
</td><td> 0.26
</td><td> in/sec
</td></tr></table>

Remember the motor too: at 1 inch per second, this slide's motor turns 60 times per inch = 3,600 rpm - far faster than most stepper motors can manage. Here the motor, not the pulses, sets the real limit, at about 0.17 to 0.28 inch per second (600 to 1,000 rpm).

### Choosing the microstep setting

1. Decide the fastest each axis needs to go. For ornamental turning this is usually slow - the spindle a few rpm, a slide a fraction of an inch per second - though a quick move back to the start is handy.
2. Work out the motor's rpm at that speed, and check the motor can do it.
3. Work out the pulses per second at that speed for a few microstep settings (the tables above), and check the controller and the drive can send and take them, with some to spare.
4. Choose the **most** microsteps that still pass both checks - the smoothest movement for the speed you need.

**Example - a slowly turning spindle:** at 9 : 1 and 6,400 pulses per turn (57,600 per revolution), one revolution in 5 minutes needs only 192 pulses a second - smooth, and easy for any controller. At full step (1,800 per revolution) the same speed is 6 pulses a second: the spindle visibly ticks round. And 6,400 still allows 208 rpm at 200,000 pulses a second, or 52 rpm at 50,000 - plenty for indexing.

## More Information

#### Web Sites

* More information is available on Wikipedia at [Stepper Motor](https://en.wikipedia.org/wiki/Stepper_motor).
* Controls for ornamental turning machines that use stepper motors include Rosetta ([rosetta.colvintools.com](https://rosetta.colvintools.com/)), ELFOS and LatheEngraver.
