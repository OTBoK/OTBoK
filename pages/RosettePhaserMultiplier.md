---
title: "Rosette Phaser / Multiplier"
permalink: /RosettePhaserMultiplier/
pmwiki: Main.RosettePhaserMultiplier
last_modified: 2024-10-19
---

---

<figure class="frame right" style="width: 300px"><a href="../assets/images/wiki/RPM-Installed.png"><img alt="Rosette Phaser / Multiplier Installed on an MDF Rose Engine Lathe" loading="lazy" src="../assets/images/wiki/RPM-Installed.png"/></a><figcaption><strong>Rosette Phaser / Multiplier Installed on<br/>an MDF Rose Engine Lathe</strong></figcaption></figure>

Tom Johanson came up with the idea of adding a second drive motor to the MDF Rose Engine Lathe, letting it drive the rotation of the rosettes. By doing this, the spindle drive motor is no longer driving the rosette rotation; only the rotation of the object being turned.

Ed French then added the functionality to use this in version 3.0 of [ELFOS](../ELFOS/) (more information about that system is available at the [MDF Rose Engine Lathe 2.0 Library](https://mdfre2.colvintools.com)).

Together, these deliver these functions for the turner:

1. multiplication of the rosette's patterns, including making virtual rosettes which would otherwise be impossible to use,
2. indexing of the rosette, separate from the object held in the spindle (as done using the worm screw on a [crossing wheel](../CrossingWheel/)),
3. phasing of the rosette (as done using phasing holes on the rosette or a [crossing wheel](../CrossingWheel/)), and
4. dynamic phasing of the rosette.

### Rosette Pattern Multiplication

<figure class="frame right" style="width: 300px"><a href="../assets/images/wiki/Oval.png"><img alt="Oval Rosette" loading="lazy" src="../assets/images/wiki/Oval.png"/></a><figcaption><strong>Oval Rosette</strong></figcaption></figure>

By rotating the rosette at a different speed from the object, the rosette's pattern will be repeated more or less often. For example, if the rosette is rotating at twice the speed of the object, then the effect will be the same as having twice the patterns on the rosette.

The picture to the right shows an oval rosette with three multiplication factors, all using the same starting point (at 9:00 in the picture).

* The black line is at 100% (i.e., no multiplication).
* <span class="c-red"> The red line is at 50%. </span> At 50%, there is only one lobe on the oval, making it rather circular.
* <span class="c-blue"> The blue line is at 200%. </span> At 200%, there are four lobes. This looks like two oval rosettes were overlaid at 90° to each other.

Below are some examples using an F-4 rosette:

<div class="figure-row"><figure class="frame" style="width: 300px"><img alt="Actual Rosette = F-4 Speed Differential = 50% Effective Rosette = F-2" loading="lazy" src="../assets/images/wiki/F4-050.png"/><figcaption>Actual Rosette = F-4<br/>Speed Differential = 50%<br/>Effective Rosette = F-2</figcaption></figure>
<figure class="frame" style="width: 300px"><img alt="Actual Rosette = F-4 Speed Differential = 75% Effective Rosette = F-3" loading="lazy" src="../assets/images/wiki/F4-075.png"/><figcaption>Actual Rosette = F-4<br/>Speed Differential = 75%<br/>Effective Rosette = F-3</figcaption></figure>
<figure class="frame" style="width: 300px"><img alt="Actual Rosette = F-4 Speed Differential = 100% Effective Rosette = F-4" loading="lazy" src="../assets/images/wiki/F4-100.png"/><figcaption>Actual Rosette = F-4<br/>Speed Differential = 100%<br/>Effective Rosette = F-4</figcaption></figure>
<figure class="frame" style="width: 300px"><img alt="Actual Rosette = F-4 Speed Differential = 125% Effective Rosette = F-5" loading="lazy" src="../assets/images/wiki/F4-125.png"/><figcaption>Actual Rosette = F-4<br/>Speed Differential = 125%<br/>Effective Rosette = F-5</figcaption></figure>
<figure class="frame" style="width: 300px"><img alt="Actual Rosette = F-4 Speed Differential = 150% Effective Rosette = F-6" loading="lazy" src="../assets/images/wiki/F4-150.png"/><figcaption>Actual Rosette = F-4<br/>Speed Differential = 150%<br/>Effective Rosette = F-6</figcaption></figure>
<figure class="frame" style="width: 300px"><img alt="Actual Rosette = F-4 Speed Differential = 200% Effective Rosette = F-8" loading="lazy" src="../assets/images/wiki/F4-200.png"/><figcaption>Actual Rosette = F-4<br/>Speed Differential = 200%<br/>Effective Rosette = F-8</figcaption></figure></div>

This opens up opportunities for the turner to have access to previously unavailable rosettes.

<div class="figure-row"><figure class="frame" style="width: 250px"><img alt="Actual Rosette = GDP-3 Speed Differential = 50% Effective Rosette = GDP-1.5 It takes 2 revolutions to complete the pattern." loading="lazy" src="../assets/images/wiki/GDP-3-050.png"/><figcaption>Actual Rosette = GDP-3<br/>Speed Differential = 50%<br/>Effective Rosette = GDP-1.5<br/>It takes 2 revolutions to complete the pattern.</figcaption></figure>
<figure class="frame" style="width: 250px"><img alt="Actual Rosette = GDP-3 Speed Differential = 100% Effective Rosette = GDP-3" loading="lazy" src="../assets/images/wiki/GDP-3-100.png"/><figcaption>Actual Rosette = GDP-3<br/>Speed Differential = 100%<br/>Effective Rosette = GDP-3</figcaption></figure>
<figure class="frame" style="width: 250px"><img alt="Actual Rosette = GDP-3 Speed Differential = 200% Effective Rosette = GDP-6" loading="lazy" src="../assets/images/wiki/GDP-3-200.png"/><figcaption>Actual Rosette = GDP-3<br/>Speed Differential = 200%<br/>Effective Rosette = GDP-6</figcaption></figure></div>

<div class="figure-row"><figure class="frame" style="width: 250px"><img alt="Actual Rosette = A-96 Speed Differential = 100% Effective Rosette = A-96" loading="lazy" src="../assets/images/wiki/A96-100.png"/><figcaption>Actual Rosette = A-96<br/>Speed Differential = 100%<br/>Effective Rosette = A-96</figcaption></figure>
<figure class="frame" style="width: 250px"><img alt="Actual Rosette = A-96 Speed Differential = 200% Effective Rosette = A-192" loading="lazy" src="../assets/images/wiki/A96-200.png"/><figcaption>Actual Rosette = A-96<br/>Speed Differential = 200%<br/>Effective Rosette = A-192</figcaption></figure></div>

Rosettes with different lobe structures have different amplitudes. For example, an F1 at 400% is very different from an F4 at 100%.

<div class="figure-row"><figure class="frame" style="width: 300px"><img alt="Actual Rosette = F-4 Speed Differential = 100% Effective Rosette = F-4" loading="lazy" src="../assets/images/wiki/F4-100.png"/><figcaption>Actual Rosette = F-4<br/>Speed Differential = 100%<br/>Effective Rosette = F-4</figcaption></figure>
<figure class="frame" style="width: 250px"><img alt="Actual Rosette = F-1 Speed Differential = 400% Effective Rosette = ???" loading="lazy" src="../assets/images/wiki/F1-400.png"/><figcaption>Actual Rosette = F-1<br/>Speed Differential = 400%<br/>Effective Rosette = ???</figcaption></figure></div>

#### "Impossible" Rosettes

<figure class="frame left" style="width: 250px"><img alt="One-Lobed Rosette" loading="lazy" src="../assets/images/wiki/Rosette-One-Lobe.png"/><figcaption><strong>One-Lobed Rosette</strong></figcaption></figure>

Tom was able to demonstrate some really unique features using his One-Lobed Rosette. By running the rosette at 16x the speed of the spindle, the effective result was a rosette which looked like the pattern shown to the left.

<figure class="frame right" style="width: 175px"><img alt="16-Lobed Virtual Rosette" loading="lazy" src="../assets/images/wiki/Rosette-One-Lobe-16x.png"/><figcaption><strong>16-Lobed Virtual Rosette</strong></figcaption></figure>

Such a pattern of rises and falls would be impossible for a rubber to follow, so this would be a rosette which would be "impossible" to use.

### Rosette Indexing

If the turner wants to adjust the rotational alignment of the rosette to the object being turned, there are a number of ways to do that; however the approach here is easiest. The steps would be:

1. <span class="c-gray"> Secure the object in the chuck, and ensure it is aligned properly along the Z axis.</span>
2. <span class="c-gray"> Ensure the cutter is properly aligned, especially along the Y axis.</span>
3. <span class="c-gray"> Rotate the spindle so that the object is set at the desired starting point for cuts.</span>
4. <span class="c-red"> Index the rosette (relative to the object held in the spindle) so that it is also aligned with the starting point for cutting. </span> This is the new functionality for the MDF Rose Engine Lathe, and is similar to what is provided by the worm screw on a crossing wheel.
5. <span class="c-gray"> Begin cutting ...</span>

An example of where this function would be quite useful is when adding ornamentation to a segmented or staved piece. The piece can be rotated so that the pattern imparted by the rosette would start wherever the turner wanted.

### Rosette Phasing

As the rosette can be indexed independently from the spindle, the effect of phasing can be also achieved. This is especially easy when using [ELFOS](../ELFOS/) as indexing can be done in divisions of a circle.

For example, if you are using a 7-sided rosette,

* 1 lobe = <sup><small>1</small></sup>/<sub><small>7</small></sub><sup>th</sup> of a circle
* <sup><small>1</small></sup>/<sub><small>2</small></sub> lobe = <sup><small>1</small></sup>/<sub><small>14</small></sub><sup>th</sup> of a circle
* <sup><small>1</small></sup>/<sub><small>4</small></sub> lobe = <sup><small>1</small></sup>/<sub><small>28</small></sub><sup>th</sup> of a circle

Each indexing of the rosette, using 28 divisions of a circle, will achieve indexing the rosette by <sup><small>1</small></sup>/<sub><small>4</small></sub> lobe.

See also, [Usage Notes](#UsageNotes).

### Dynamic Rosette Phasing

<figure class="frame right" style="width: 200px"><a href="../assets/images/wiki/RPM-Tudor-8.jpeg"><img alt="Tudor-8 pattern wrapped 180° around a cylinder" loading="lazy" src="../assets/images/wiki/RPM-Tudor-8.jpeg"/></a><figcaption><strong>Tudor-8 pattern wrapped<br/>180° around a cylinder</strong></figcaption></figure>

With the historical way in which phasing has been implemented, a series of cuts would be made, and then the rosette would be rotated (phased) relative to the object being cut. This certainly enabled some wonderful artistic effects.

With dynamic phasing, there is no need to stop the cutting before phasing.

An example of where this function would be useful is when cutting along the side of a piece using a linear or curvilinear slide. As the cutter is moved along the piece, the rosette can be phased dynamically. The effect would be to impart the rosette's design helically along the object, similar to screw threads.

The piece shown to the right shows such a pattern of rosette rotation.

## Examples of this device in use

<figure class="frame right" style="width: 300px"><img alt="Oval Rosette" loading="lazy" src="../assets/images/wiki/Rosette-Paper-Chuck---Oval-Near-Side-Rot.png"/><figcaption><strong>Oval Rosette</strong></figcaption></figure>

Tom Johanson did some testing surrounding the multiplication of the rosette's patterns. His tests were to try various options on the multiplication percentage when using an oval rosette. The oval rosette was chosen as its pattern collapses when the cut radius is small. This can be seen in the paper chuck drawing of an oval rosettes's pattern, shown to the right.

In this testing, the relationship of the rosette to the spindle's speed is reflected in the table below. All the drawings were made at a small diameter, with the same pen setting, and the same amplitude adjustment (100%).

What was found is that the percentage selection can drive an increase or decrease in the number of lobes (as noted above). Where there is an integer number of lobes, the results were shown in the table below on a row basis.

The columns in the table below, the number of revolutions, represents the full revolutions required to complete the pattern.

<table class="grid pictures">
<tr><th></th><th colspan="8">Revolutions</th></tr>
<tr><th></th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th><th>7</th><th>8</th></tr>
<tr><th>1<br/>Lobe</th><td><img alt="" src="../assets/images/wiki/RPM-L1-P50-R1.png" width="100"/><br/> 50%</td><td><img alt="" src="../assets/images/wiki/RPM-L1-P25-R2.png" width="100"/><br/> 25%</td><td><img alt="" src="../assets/images/wiki/RPM-L1-P16.666-R3.png" width="100"/><br/> 16.667%</td><td><img alt="" src="../assets/images/wiki/RPM-L1-P12.5-R4.png" width="100"/><br/> 12.5%</td><td><img alt="" src="../assets/images/wiki/RPM-L1-P10-R5.png" width="100"/><br/> 10%</td><td><img alt="" src="../assets/images/wiki/RPM-L1-P8.333-R6.png" width="100"/><br/> 8.333%</td><td><img alt="" src="../assets/images/wiki/RPM-L1-P7.1429-R7.png" width="100"/><br/> 7.1429%</td><td><img alt="" src="../assets/images/wiki/RPM-L1-P6.25-R8.png" width="100"/><br/> 6.25%</td></tr>
<tr><th>2<br/>Lobes</th><td><img alt="" src="../assets/images/wiki/RPM-L2-P100-R1.png" width="100"/><br/> 100%</td><td><strong><em>n/a</em></strong><br/>50% = 1 lobe,<br/>1 revolution</td><td><img alt="" src="../assets/images/wiki/RPM-L2-P33.33-R3.png" width="100"/><br/> 33.333%</td><td><strong><em>n/a</em></strong><br/>25% = 1 lobe,<br/>2 revolutions</td><td><img alt="" src="../assets/images/wiki/RPM-L2-P20-R5.png" width="100"/><br/> 20%</td><td><strong><em>n/a</em></strong><br/>16.667% = 1 lobe,<br/>3 revolutions</td><td><img alt="" src="../assets/images/wiki/RPM-L2-P14.286-R7.png" width="100"/><br/> 14.286%</td><td><strong><em>n/a</em></strong><br/>12.5% = 1 lobe,<br/>4 revolutions</td></tr>
<tr><th>3<br/>Lobes</th><td><img alt="" src="../assets/images/wiki/RPM-L3-P150-R1.png" width="100"/><br/> 150%</td><td><img alt="" src="../assets/images/wiki/RPM-L3-P75-R2.png" width="100"/><br/> 75%</td><td><strong><em>n/a</em></strong><br/>50% = 1 lobe,<br/>1 revolution</td><td><img alt="" src="../assets/images/wiki/RPM-L3-P37.5-R4.png" width="100"/><br/> 37.5%</td><td><img alt="" src="../assets/images/wiki/RPM-L3-P30-R5.png" width="100"/><br/> 30%</td><td><strong><em>n/a</em></strong><br/>25% = 1 lobe,<br/>2 revolutions</td><td><img alt="" src="../assets/images/wiki/RPM-L3-P21.429-R7.png" width="100"/><br/> 21.429%</td><td><img alt="" src="../assets/images/wiki/RPM-L3-P18.75-R8.png" width="100"/><br/> 18.75%</td></tr>
<tr><th>4<br/>Lobes</th><td><img alt="" src="../assets/images/wiki/RPM-L4-P200-R1.png" width="100"/><br/> 200%</td><td><strong><em>n/a</em></strong><br/>100% = 2 lobes,<br/>1 revolution</td><td><img alt="" src="../assets/images/wiki/RPM-L4-P66.667-R3.png" width="100"/><br/> 66.67%</td><td><strong><em>n/a</em></strong><br/>50% = 1 lobe,<br/>1 revolution</td><td><img alt="" src="../assets/images/wiki/RPM-L4-P40-R5.png" width="100"/><br/> 40%</td><td><strong><em>n/a</em></strong><br/>33.333% = 2 lobes,<br/>2 revolutions</td><td><img alt="" src="../assets/images/wiki/RPM-L4-P28.971-R7.png" width="100"/><br/> 28.571%</td><td><strong><em>n/a</em></strong><br/>25% = 1 lobe,<br/>2 revolutions</td></tr>
<tr><th>5<br/>Lobes</th><td><img alt="" src="../assets/images/wiki/RPM-L5-P250-R1.png" width="100"/><br/> 250%</td><td><img alt="" src="../assets/images/wiki/RPM-L5-P125-R2.png" width="100"/><br/> 125%</td><td><img alt="" src="../assets/images/wiki/RPM-L5-P83.333-R3.png" width="100"/><br/> 83.333%</td><td><img alt="" src="../assets/images/wiki/RPM-L5-P62.5-R4.png" width="100"/><br/> 62.5%</td><td><strong><em>n/a</em></strong><br/>50% = 1 lobe,<br/>1 revolution</td><td><img alt="" src="../assets/images/wiki/RPM-L5-P41.666-R6.png" width="100"/><br/> 41.667%</td><td><img alt="" src="../assets/images/wiki/RPM-L5-P35.714-R7.png" width="100"/><br/> 35.714%</td><td><img alt="" src="../assets/images/wiki/RPM-L5-P31.25-R8.png" width="100"/><br/> 31.25%</td></tr>
<tr><th>6<br/>Lobes</th><td><img alt="" src="../assets/images/wiki/RPM-L6-P300-R1.png" width="100"/><br/> 300%</td><td><strong><em>n/a</em></strong><br/>150% = 3 lobes,<br/>1 revolution</td><td><strong><em>n/a</em></strong><br/>100% = 2 lobes,<br/>1 revolution</td><td><strong><em>n/a</em></strong><br/>75% = 3 lobe,<br/>2 revolutions</td><td><img alt="" src="../assets/images/wiki/RPM-L6-P60-R5.png" width="100"/><br/> 60%</td><td><strong><em>n/a</em></strong><br/>50% = 1 lobe,<br/>1 revolution</td><td><img alt="" src="../assets/images/wiki/RPM-L6-P42.857-R7.png" width="100"/><br/> 42.857%</td><td><strong><em>n/a</em></strong><br/>37.5% = 3 lobe,<br/>4 revolutions</td></tr>
<tr><th>7<br/>Lobes</th><td><img alt="" src="../assets/images/wiki/RPM-L7-P350-R1.png" width="100"/><br/> 350%</td><td><img alt="" src="../assets/images/wiki/RPM-L7-P175-R2.png" width="100"/><br/> 175%</td><td><img alt="" src="../assets/images/wiki/RPM-L7-P116.666-R3.png" width="100"/><br/> 116.667%</td><td><img alt="" src="../assets/images/wiki/RPM-L7-P87.5-R4.png" width="100"/><br/> 87.5%</td><td><img alt="" src="../assets/images/wiki/RPM-L7-P70-R5.png" width="100"/><br/> 70%</td><td><img alt="" src="../assets/images/wiki/RPM-L7-P58.33-R6.png" width="100"/><br/> 58.33%</td><td><strong><em>n/a</em></strong><br/>50% = 1 lobe,<br/>1 revolution</td><td><img alt="" src="../assets/images/wiki/RPM-L7-P43.75-R8.png" width="100"/><br/> 43.75%</td></tr>
<tr><th>8<br/>Lobes</th><td><img alt="" src="../assets/images/wiki/RPM-L8-P400-R1.png" width="100"/><br/> 400%</td><td><strong><em>n/a</em></strong><br/>200% = 4 lobes,<br/>1 revolution</td><td><img alt="" src="../assets/images/wiki/RPM-L8-P133.33-R3.png" width="100"/><br/> 133.33%</td><td><strong><em>n/a</em></strong><br/>100% = 2 lobes,<br/>1 revolution</td><td><img alt="" src="../assets/images/wiki/RPM-L8-P80-R5.png" width="100"/><br/> 80%</td><td><strong><em>n/a</em></strong>'<br/>66.67% = 4 lobes,<br/>3 revolutions</td><td><img alt="" src="../assets/images/wiki/RPM-L8-P57.143-R7.png" width="100"/><br/> 57.143%</td><td><strong><em>n/a</em></strong><br/>50% = 1 lobe,<br/>1 revolution</td></tr>
<tr><th>9<br/>Lobes</th><td><img alt="" src="../assets/images/wiki/RPM-L9-P450-R1.png" width="100"/><br/> 450%</td><td><img alt="" src="../assets/images/wiki/RPM-L9-P225-R2.png" width="100"/><br/> 225%</td><td><strong><em>n/a</em></strong><br/>300% = 6 lobes,<br/>1 revolution</td><td><img alt="" src="../assets/images/wiki/RPM-L9-P112.5-R4.png" width="100"/><br/> 112.5%</td><td><img alt="" src="../assets/images/wiki/RPM-L9-P90-R5.png" width="100"/><br/> 90%</td><td><strong><em>n/a</em></strong><br/>75% = 3 lobes,<br/>2 revolutions</td><td><img alt="" src="../assets/images/wiki/RPM-L9-P64.286-R7.png" width="100"/><br/> 64.286%</td><td><img alt="" src="../assets/images/wiki/RPM-L9-P56.23-R8.png" width="100"/><br/> 56.23%</td></tr>
<tr><th>10<br/>Lobes</th><td><img alt="" src="../assets/images/wiki/RPM-L10-P500-R1.png" width="100"/><br/> 500%</td><td><strong><em>n/a</em></strong><br/>250% = 5 lobes,<br/>1 revolution</td><td><img alt="" src="../assets/images/wiki/RPM-L10-P166.66-R3.png" width="100"/><br/> 166.67%</td><td><strong><em>n/a</em></strong><br/>125% = 5 lobes,<br/>1 revolutions</td><td><strong><em>n/a</em></strong><br/>100% = 2 lobes,<br/>1 revolution</td><td><strong><em>n/a</em></strong><br/>83.33% = 5 lobes,<br/>3 revolutions</td><td><img alt="" src="../assets/images/wiki/RPM-L10-P71.429-R7.png" width="100"/><br/> 71.429%</td><td><strong><em>n/a</em></strong><br/>62.5% = 5 lobes,<br/>4 revolutions</td></tr>
</table>

To generalize what was found, for a given number of Lobes(L),

<div class="indent" markdown="1">

M3Speed<sub>L</sub> = Lobes × 50%

</div>

There are solutions also at harmonic values to this speed. So, for a given harmonic value (H),

<div class="indent" markdown="1">

M3Speed<sub>LH</sub> = M3Speed<sub>L</sub> ÷ H

</div>

What was also found is that the number of revolutions (R) required to complete the pattern equals the harmonic.

<div class="indent" markdown="1">

R = H

</div>

<div class="figure-text"><figure class="frame" style="width: 140px"><img alt="5 Lobes 3d Harmonic" loading="lazy" src="../assets/images/wiki/RPM-L5-P83.333-R3.png"/><figcaption><strong>5 Lobes</strong><br/><strong>3d Harmonic</strong></figcaption></figure>
<div>
<p>So, if you want 5 lobes with a design at the 3rd harmonic, the speed of M3 would need to be:
</p>
<div class="indent">L = 5
<br/>H = 3
<br/>R = 3
<br/><br/>M3Speed<sub>L5</sub> = 5 × 50%
<br/>M3Speed<sub>L5</sub> = 250%
<br/><br/>M3Speed<sub>L5H3</sub> = 250% ÷ 3
<br/>M3Speed<sub>L5H3</sub> = 83.33%
</div>
</div></div>

<p>Where there are blank cells in this table, there is no good solution.  For example, there are desired solutions such as:
</p>
<div class="indent">L = 3
<br/>H = 3
<br/><br/>M3Speed<sub>L3</sub> = 3 × 50%
<br/>M3Speed<sub>L3</sub> = 150%
<br/><br/>M3Speed<sub>L3H3</sub> = 150% ÷ 3
<br/>M3Speed<sub>L3H3</sub> = 50%
</div>

<div class="figure-text"><figure class="frame" style="width: 140px"><img alt="1 Lobe 1st Harmonic" loading="lazy" src="../assets/images/wiki/RPM-L1-P50-R1.png"/><figcaption><strong>1 Lobe</strong><br/><strong>1st Harmonic</strong></figcaption></figure>
<div>
<p>In theory that should work; however we also know that 50% yields a 1 Lobe object at the 1st harmonic.
</p>
</div></div>

---

<figure class="frame right" style="width: 250px"><img alt="Bumpy Ellipse Rosette" loading="lazy" src="../assets/images/wiki/Rosette-Paper-Chuck---Bumpy-Ellipse-Near-Side-Rot.png"/><figcaption><strong>Bumpy Ellipse Rosette</strong></figcaption></figure>

Tom Johanson then ran a subset of this test again using the Bumpy Ellipse rosette.

What is greatly interesting here is how, at 11 and 12 revolutions, the bumps on the rosette become lobes in the design.

<table class="grid pictures">
<tr><th colspan="7">Revolutions</th></tr>
<tr><th></th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr>
<tr><th>5<br/>Lobes</th><td><img alt="" src="../assets/images/wiki/RPM-Bumpy-L5-P250-R1.png" width="100"/><br/> 250%</td><td><img alt="" src="../assets/images/wiki/RPM-Bumpy-L5-P125-R2.png" width="100"/><br/> 125%</td><td><img alt="" src="../assets/images/wiki/RPM-Bumpy-L5-P83.33-R3.png" width="100"/><br/> 83.33%</td><td><img alt="" src="../assets/images/wiki/RPM-Bumpy-L5-P62.5-R4.png" width="100"/><br/> 62.5%</td><td><strong><em>n/a</em></strong></td><td><img alt="" src="../assets/images/wiki/RPM-Bumpy-L5-P41.666-R6.png" width="100"/><br/> 41.666%</td></tr>
</table>

<table class="grid pictures">
<tr><th colspan="7">Revolutions</th></tr>
<tr><th></th><th>7</th><th>8</th><th>9</th><th>10</th><th>11</th><th>12</th></tr>
<tr><th>5<br/>Lobes<br/>(cont'd)</th><td><img alt="" src="../assets/images/wiki/RPM-Bumpy-L5-P35.714-R7.png" width="100"/><br/> 35.714%</td><td><img alt="" src="../assets/images/wiki/RPM-Bumpy-L5-P31.25-R8.png" width="100"/><br/> 31.25%</td><td><img alt="" src="../assets/images/wiki/RPM-Bumpy-L5-P27.777-R9.png" width="100"/><br/> 27.777%</td><td><strong><em>n/a</em></strong></td><td><img alt="" src="../assets/images/wiki/RPM-Bumpy-L5-P22.727-R11.png" width="100"/><br/> 22.727%</td><td><img alt="" src="../assets/images/wiki/RPM-Bumpy-L5-P20.833-R12.png" width="100"/><br/> 20.833%</td></tr>
</table>

<a id="UsageNotes"></a>

## Usage Notes

### Phasing a Rosette's Design

Phasing of the design can be achieved by:

* Indexing the rosette whilst keeping the spindle fixed, or
* Indexing the spindle whilst keeping the rosette fixed.

It is recommended that you pick one approach and always use that one. This will develop muscle memory and make repeatability easier. Otherwise it would be too easy to make a mistake.

### Phasing a Virtualized Rosette's Design

When using rosette multiplication, the indexing for phasing is different when indexing the rosette than when indexing the spindle.

**<u>Example</u>**
For this example, an 8-sided rosette will be virtualized to be 7-sided by rotating the rosette at <sup><small>7</small></sup>/<sub><small>8</small></sub> speed (87.5%) of the spindle. The spindle (and the object) continues to run at 100%.

<table class="grid">
<tr><th rowspan="2"></th><th rowspan="2">Speed</th><th rowspan="2">Lobes in 360°</th><th colspan="2">Full Lobe</th><th colspan="2">Half Lobe</th></tr>
<tr><th>Degrees</th><th>Divisions of a Circle</th><th>Degrees</th><th>Divisions of a Circle</th></tr>
<tr><th>Rosette</th><td>87.5%</td><td>8 lobes</td><td>45°</td><td>8</td><td>22.5°</td><td>16</td></tr>
<tr><th>Spindle</th><td>100.0%</td><td>7 lobes</td><td>~51.4286°</td><td>7</td><td>~25.7143°</td><td>14</td></tr>
</table>

Phasing of the design half a lobe can be achieved by:

* indexing the rosette, using 16 divisions of a circle or 22.5°, or
* indexing the spindle (i.e., the object), using 14 divisions of a circle or 25.7142857143°.

The recommended approach is to always index the rosette. This way, any virtualization to achieve a different number of lobes can be ignored.

### Indexing with ELFOS

When using ELFOS, be certain indexing is set the way you want.

* For certain operations, you will want to have the spindle and M3 synchronized so that the index operation rotates both simultaneously. In those cases, be sure the Synchro is set to on.
* If you are wanting to use the Index function to phase only the rosette (and not the spindle), then the spindle and M3 should not be synchronized. In those cases, be sure the Synchro is set to off.

## How it works

* This [YouTube video](https://youtu.be/fbBeYa45JPg) overviews what it is, how it is attached to the rose engine lathe, and discusses how it works.

## Notes on making one

The instructions for making one are in a manual at the [MDF Rose Engine Lathe 2.0 Library](https://mdfre2.colvintools.com). There is a red book there titled, [Jigs, Fixtures, & Add-Ons](https://mdfre2.colvintools.com/Documents/MDF%20RE%202.0%20-%20Instructions,%20Jigs,%20Fixtures,%20and%20Add-Ons.pdf).
