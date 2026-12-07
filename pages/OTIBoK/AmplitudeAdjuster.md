---
title: "Amplitude Adjuster"
permalink: /OTIBoK/AmplitudeAdjuster/
pmwiki: OTIBoK.AmplitudeAdjuster
last_modified: 2022-12-18
---

## Overview

<figure class="frame right" style="width: 400px"><img alt="Amplitude Adjuster Terminology" loading="lazy" src="../../assets/images/wiki/AA-1.png"/><figcaption><strong>Amplitude Adjuster Terminology</strong></figcaption></figure>

A rosette's amplitude is the measure of the movement that the rosette imparts upon the spindle. At times, that amplitude may be too great or too small for what the artist wants to achieve. These include:

* an amplitude of 0.070" may be fine for a bowl, but that would be mountainous on a pen.
* that same amplitude may be too small for a collar on a larger form.

An Amplitude Adjuster is used to reduce or increase the amplitude of the Rosette. (Reducing the amplitude is the most common use; it is rare to increase it.)

So, the amplitude adjuster extends the capabilities for a given rosette. For example, if you use an amplitude adjuster, then you will not have to buy a new 24-lobe rosette with a different amplitude for each operation, when you only want to adjust the amplitude.

## Examples of this device in use

The amplitude adjuster I made for my [MDF rose engine lathe](https://mdfre2.colvintools.com) is outlined on [this web page link](https://mdfre2.colvintools.com/Documents/MDF%20RE%202.0%20-%20Instructions,%20Jigs,%20Fixtures,%20and%20Add-Ons.pdf).

[This video](https://youtu.be/VDwb5xCJsiE) below shows it in action.

The amplitude adjuster which Al Collins implemented on his , is a horizontal amplitude adjuster (using a design from Fred Armbruster). The video on that web page shows well how this works.

## Usage Notes

There are two types of amplitude adjusters : horizontal and vertical. The horizontal one is simpler, but cannot be easily implemented on an MDF Rose Engine due to space constraints, among other reasons. The concepts below apply to that one.

<figure class="frame right" style="width: 425px"><img alt="Amplitude Adjustment" loading="lazy" src="../../assets/images/wiki/AAValues.png"/><figcaption><strong>Amplitude Adjustment</strong></figcaption></figure>

The chart to the right shows the effects Tom Johanson measured on his vertical amplitude adjuster.

* Y axis - the vertical distance (in inches) that the amplitude adjuster Rubber (the green part above) is positioned from the spindle axis. In this case, a movement above the spindle axis is a positive number; below is a negative number.
  * Positive (+) numbers are distances above the spindle axis, away from the headstock pivot point.
  * Zero is positioning the amplitude adjuster Rubber at the spindle axis. At this point, there is no amplitude adjustment (e.g., 100%).
  * Negative (-) numbers are distances below the spindle axis, towards the headstock pivot point.
* X axis - the effective amplitude (as a % of the rosette's amplitude)

Tom's amplitude adjuster is based on a slightly different design than the one I built, but the curve is the same. You can notice that the amplitude adjustment is not a straight line; rather, it is curved.

## How it works

An amplitude adjuster is a lever. By adjusting the pivot point (fulcrum), the effect of the rosette is amplified (usually in a negative way).

The calculation for how the length of each of these segments of the lever's arms changes the movement is:

<p class="center"> <p><figure class="frame center plain"><img alt="RubberDistanceDown = \left(\frac{HeadStockLeverArmLength \cdot AALeverArmLength \cdot \left(1 - AA\% \right)} {HeadStockLeverArmLength - \left(AALeverArmLength \cdot AA\% \right)} \right)" class="formula" loading="lazy" src="https://chart.googleapis.com/chart?cht=tx&amp;chl=RubberDistanceDown%3D%5Cleft%28%5Cfrac%7BHeadStockLeverArmLength%5Ccdot+AALeverArmLength%5Ccdot%5Cleft%281-AA%5C%25%5Cright%29%7D%7BHeadStockLeverArmLength-%5Cleft%28AALeverArmLength%5Ccdot+AA%5C%25%5Cright%29%7D%5Cright%29" title="RubberDistanceDown = \left(\frac{HeadStockLeverArmLength \cdot AALeverArmLength \cdot \left(1 - AA\% \right)} {HeadStockLeverArmLength - \left(AALeverArmLength \cdot AA\% \right)} \right)"/></figure></p>
</p>

or

<p class="center"> <p><figure class="frame center plain"><img alt="AA\% = \left(\frac{ HeadStockLeverArmLength \cdot \left( AALeverArmLength - RubberDistanceDown \right)} { AALeverArmLength \cdot \left( HeadStockLeverArmLength - RubberDistanceDown \right) } \right) \cdot 100\%" class="formula" loading="lazy" src="https://chart.googleapis.com/chart?cht=tx&amp;chl=AA%5C%25%3D%5Cleft%28%5Cfrac%7BHeadStockLeverArmLength%5Ccdot%5Cleft%28AALeverArmLength-RubberDistanceDown%5Cright%29%7D%7BAALeverArmLength%5Ccdot%5Cleft%28HeadStockLeverArmLength-RubberDistanceDown%5Cright%29%7D%5Cright%29%5Ccdot+100%5C%25" title="AA\% = \left(\frac{ HeadStockLeverArmLength \cdot \left( AALeverArmLength - RubberDistanceDown \right)} { AALeverArmLength \cdot \left( HeadStockLeverArmLength - RubberDistanceDown \right) } \right) \cdot 100\%"/></figure></p>
</p>

## More Information

### Published Articles

* **Amplitude Adjusters** by Al Collins. Al explains the history of amplitude adjusters and how they work, then surveys the current crop of these very useful rose engine accessories.
   [Ornamental Turners International](https://ornamentalturners.org) Newsletter, Volume 27, No. 1 - May, 2020, pg. 16
* **Amplitude Adjuster for an MDF Rose Engine** by Rich Colvin.
   [Ornamental Turners International](https://ornamentalturners.org) Newsletter, Volume 26, No. 2 - Winter, 2019, pg. 23
