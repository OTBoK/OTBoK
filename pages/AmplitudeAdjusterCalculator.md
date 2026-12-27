---
title: "Amplitude Adjuster Calculator"
permalink: /AmplitudeAdjusterCalculator/
pmwiki: Main.AmplitudeAdjusterCalculator
last_modified: 2026-12-27
---

This works out where to set the rubber on a vertical [amplitude adjuster](../AmplitudeAdjuster/) (AA), or what amplitude a rubber setting gives. It suits any rose engine with that type of adjuster.

1. Enter the two lever arm lengths for your machine.
2. Type in either the **Amplitude** or the **Rubber Distance Down**. The other one is worked out as you type.

<div class="aa-calc" markdown="0">
<form autocomplete="off" onsubmit="return false">
  <h2 id="YourMachine">Your Machine</h2>
  <div class="aa-row">
    <label for="aa-h">Headstock Lever Arm Length</label>
    <span class="aa-value"><input id="aa-h" type="number" inputmode="decimal" step="any" min="0" value="12"> in</span>
    <span class="aa-mm"><span id="aa-h-mm">–</span> mm</span>
    <p>From the headstock's pivot point to the center of the spindle</p>
  </div>
  <div class="aa-row">
    <label for="aa-a">AA Lever Arm Length</label>
    <span class="aa-value"><input id="aa-a" type="number" inputmode="decimal" step="any" min="0" value="8"> in</span>
    <span class="aa-mm"><span id="aa-a-mm">–</span> mm</span>
    <p>From the amplitude adjuster's pivot point to the center of the spindle</p>
  </div>
  <h2 id="Adjustment">Adjustment: Type in Either Box</h2>
  <div class="aa-row">
    <label for="aa-p">Amplitude</label>
    <span class="aa-value"><input id="aa-p" type="number" inputmode="decimal" step="any" min="0" value="100" aria-describedby="aa-message"> %</span>
    <span class="aa-mm"></span>
    <p>The amplitude of the cut, as a percentage of the rosette's own amplitude</p>
  </div>
  <div class="aa-row">
    <label for="aa-r">Rubber Distance Down</label>
    <span class="aa-value"><input id="aa-r" type="number" step="any" aria-describedby="aa-message"> in</span>
    <span class="aa-mm"><span id="aa-r-mm">–</span> mm</span>
    <p>How far the rubber (red in the picture) is below the center of the spindle; negative if it is above</p>
  </div>
  <p id="aa-message" class="aa-message" role="status"></p>
</form>
<noscript><p><strong>This calculator needs JavaScript, which is turned off in your browser.</strong></p></noscript>
</div>

The result is an estimate; check it on your machine before cutting.

## What to Measure

<figure class="frame right" style="width: 400px"><a href="../assets/images/wiki/AACalc.png"><img alt="A vertical amplitude adjuster, showing the Headstock Lever Arm Length, the AA Lever Arm Length and the Rubber Distance Down, all measured from the center of the spindle" src="../assets/images/wiki/AACalc.png"/></a></figure>

* The **AA rubber** (blue in the picture) rides on the rosette, level with the center of the spindle.
* The **rubber** (red in the picture) is moved up or down to adjust the amplitude. How far it is below the center of the spindle is the **Rubber Distance Down**.
* The **Headstock Lever Arm Length** is fixed for your machine.
* The **AA Lever Arm Length** is fixed for your amplitude adjuster. If you have more than one, use the length for the one you are using.

The formulas are in [How it works](../AmplitudeAdjuster/#how-it-works) on the Amplitude Adjuster page.

<script src="../assets/js/aa-calculator.js"></script>
