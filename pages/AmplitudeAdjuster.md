---
title: "Amplitude Adjuster"
permalink: /AmplitudeAdjuster/
pmwiki: Main.AmplitudeAdjuster
last_modified: 2026-12-27
---

## Overview

<figure class="frame right" style="width: 400px"><a href="../assets/images/wiki/AA-1.png"><img alt="Vertical Amplitude Adjuster Terminology" loading="lazy" src="../assets/images/wiki/AA-1.png"/></a><figcaption><strong>Vertical Amplitude Adjuster Terminology</strong></figcaption></figure>

A rosette's amplitude is the measure of the movement that the rosette imparts upon the spindle. At times, that amplitude may be too great or too small for what the artist wants to achieve. These include:

* an amplitude of 0.070" may be fine for a bowl, but that would be mountainous on a pen.
* that same amplitude may be too small for a collar on a larger form.

An Amplitude Adjuster is used to reduce or increase the amplitude of the Rosette. (Reducing the amplitude is the most common use; it is rare to increase it.)

So, the amplitude adjuster extends the capabilities for a given rosette. For example, if you use an amplitude adjuster, then you will not have to buy a new 24-lobe rosette with a different amplitude for each operation, when you only want to adjust the amplitude.

---
### Enhancements to the Standard Amplitude Adjuster

<figure class="frame right" style="width: 200px"><a href="../assets/images/wiki/AA_Dynamic.png"><img alt="Dynamic Amplitude Adjuster on an MDF Rose Engine 2.0" loading="lazy" src="../assets/images/wiki/AA_Dynamic.png"/></a><figcaption><strong>Dynamic Amplitude Adjuster on an</strong><br class="clearboth"/><strong>MDF Rose Engine 2.0</strong></figcaption></figure>

One enhancement implemented on the MDF Rose Engine 2.0 is a **dynamic amplitude adjuster**. This allows the amount of amplitude adjustment to be dynamically changed as the piece is being cut.

This is used in conjunction with some other device such as a curvilinear slide.

There are at least two use cases, and they apply to the turning of tapered pieces (items which have a different diameter on one end from the other end).

1. The artist desires that the rosette's design stay consistent across the length of the taper. An example of this is to use the puffy-4 rosette to make a square piece, and keep the sides square despite the changing diameter.

2. The artist desires that the rosette's design change across the length of the taper. An example of this is using an F-4 rosette to make the post for a ring stand.
The upper part of the post will need a very low amplitude to not be to "pointy", but much of the design for that rosette will be lost.
Towards the bottom of that post, the amplitude can be increased as the diameter is increased, displaying more of the rosette's design.

## Examples of this device in use

The amplitude adjuster I made for my [MDF rose engine lathe](https://mdfre2.colvintools.com) is outlined on [this web page link](https://mdfre2.colvintools.com/Documents/MDF%20RE%202.0%20-%20Instructions,%20Jigs,%20Fixtures,%20and%20Add-Ons.pdf).

[This video](https://youtu.be/VDwb5xCJsiE) below shows it in action.

The amplitude adjuster which Al Collins implemented on his MADE lathe, is a horizontal amplitude adjuster (using a design from Fred Armbruster).

## Usage Notes

There are two types of amplitude adjusters : horizontal and vertical. The horizontal one is simpler, but cannot be easily implemented on an MDF Rose Engine due to space constraints, among other reasons. The concepts below apply to the vertical amplitude adjuster.

<figure class="frame right" style="width: 425px"><a href="../assets/images/wiki/AAValues.png"><img alt="Vertical Amplitude Adjustment" loading="lazy" src="../assets/images/wiki/AAValues.png"/></a><figcaption><strong>Vertical Amplitude Adjustment</strong></figcaption></figure>

The chart to the right shows the effects Tom Johanson measured on his vertical amplitude adjuster.  The axes for this chart are explained below.

* Y axis - the vertical distance (in inches) that the amplitude adjuster rubber (the red part shown in the picture above) is positioned from the spindle's axis of rotation. In this case, a movement above the spindle axis is a positive number; below is a negative number.
  * Positive (+) numbers are distances above the spindle axis, away from the headstock pivot point.
  * Zero is positioning the amplitude adjuster Rubber at the spindle axis. At this point, there is no amplitude adjustment (e.g., 100%).
  * Negative (-) numbers are distances below the spindle axis, towards the headstock pivot point.
* X axis - the effective amplitude achieved (as a % of the rosette's amplitude)

Tom's amplitude adjuster is based on a slightly different design than the one I built, but the curve is the same. You can notice that the amplitude adjustment is not a straight line; rather, it is curved.

Aside:  Ray Simmons noted that a [rubber](../Rubber/) with a large radius effectively works as an amplitude adjuster by smoothing out the ups and down of the lobes.

## How it works

An amplitude adjuster is a lever. By adjusting the pivot point (fulcrum), the effect of the rosette is amplified (usually to reduce the amplification).

### Vertical Amplitude Adjusters with Vertical AA Rubber Movement

<figure class="frame right" style="width: 350px"><a href="../assets/images/wiki/AACalc.png"><img alt="" loading="lazy" src="../assets/images/wiki/AACalc.png"/></a></figure>

The calculation for how the length of each of these segments of the lever's arms changes the amplification is:

<dl class="symbols">
  <dt>HLAL</dt><dd>Headstock Lever Arm Length</dd>
  <dt>AALAL</dt><dd>AA Lever Arm Length</dd>
  <dt>RDD</dt><dd>Rubber Distance Down</dd>
</dl>

<div class="formula" markdown="0">
<math display="block">
  <mrow>
    <mi>AA%</mi><mo>=</mo>
    <mfrac>
      <mrow><mi>HLAL</mi><mo>&#x22C5;</mo><mo>(</mo><mi>AALAL</mi><mo>&#x2212;</mo><mi>RDD</mi><mo>)</mo></mrow>
      <mrow><mi>AALAL</mi><mo>&#x22C5;</mo><mo>(</mo><mi>HLAL</mi><mo>&#x2212;</mo><mi>RDD</mi><mo>)</mo></mrow>
    </mfrac>
    <mo>&#x00D7;</mo><mn>100</mn><mi mathvariant="normal">%</mi>
  </mrow>
</math>
</div>

or

<div class="formula" markdown="0">
<math display="block">
  <mrow>
    <mi>RDD</mi><mo>=</mo>
    <mfrac>
      <mrow><mi>HLAL</mi><mo>&#x22C5;</mo><mi>AALAL</mi><mo>&#x22C5;</mo><mo>(</mo><mn>1</mn><mo>&#x2212;</mo><mi>AA%</mi><mo>)</mo></mrow>
      <mrow><mi>HLAL</mi><mo>&#x2212;</mo><mi>AALAL</mi><mo>&#x22C5;</mo><mi>AA%</mi></mrow>
    </mfrac>
  </mrow>
</math>
</div>

The [Amplitude Adjuster Calculator](../AmplitudeAdjusterCalculator/) does this for you, either way round.

Based on those equations, the **AA Lever Arm** must not be attached to the headstock at the axis of the headstock's rotation (i.e., the AA Lever Arm Length ≠ Headstock Lever Arm Length).

### Vertical Amplitude Adjusters with Horizontal AA Rubber Movement

<figure class="frame right" style="width: 350px"><a href="../assets/images/wiki/AACalc2.png"><img alt="" loading="lazy" src="../assets/images/wiki/AACalc2.png"/></a></figure>

Jean-Claude Charpignon developed this type of AA for his fixed tool machine.

*(Still working on the math for this one ...)*

## Notes on making one

Some lessons learnt include:

1. The pivot point for the amplitude adjuster's lever arm must not be the axis of rotation for the headstock (i.e., Headstock Lever Arm Length must be different from the AA Lever Arm Length).
2. The rosette rubber shapes are easy to model in a 3D CAD program (e.g., Fusion 360), and then 3D print.
3. A 3D-printed rosette rubber works well.

#### Dynamic Amplitude Adjusters

1. When implementing a dynamic amplitude adjuster, add one or more limit switches. The AA is usually implemented on the side of the machine away from the operator, so limit switches can help ensure the movement of the rubber does not crash against the limits of movement.

---

The instructions for making one for the MDF Rose Engine 2.0 are in the [MDF Rose Engine 2.0 Library](https://mdfre2.colvintools.com/).

## More Information

#### Published Articles

* "Amplitude Adjusters" by Al Collins. Al explains the history of amplitude adjusters and how they work, then surveys the current crop of these very useful rose engine accessories.
   *[Ornamental Turners International](https://ornamentalturners.org) Newsletter*, Volume 27, No. 1 - May, 2020, pg. 16
* "Amplitude Adjuster for an MDF Rose Engine" by Rich Colvin.
   *[Ornamental Turners International](https://ornamentalturners.org) Newsletter*, Volume 26, No. 2 - Winter, 2019, pg. 23

#### Web Sites

* [MDF Rose Engine 2.0 Library](https://mdfre2.colvintools.com/)
