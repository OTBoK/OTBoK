---
title: "Startup Activities"
permalink: /StartupActivities/
pmwiki: Main.StartupActivities
last_modified: 2026-12-07
---

---

These steps are good ones to follow at the start of an ornamental turning session. They are practices learned after years of having not done them and regretted it when the end was achieved.

The directions are in <span class="c-blue"> blue. </span> Commentary is in black.

## Start with Protecting Your Health

Ornamental turning produces a lot of very fine dust, and this fine dust can be even more damaging than the sawdust you see. It is easy to inhale and can get deep into your lungs. Eric Meier noted on [The Wood Database](https://www.wood-database.com),

<div class="indent" markdown="1">

Forget about the large chips and visible sawdust: perhaps the most damaging element is the invisible fine dust (sometimes called "coarse inhalable particles" ranging from 2-10 microns). Basically, these tiny bits of sawdust float around the air and linger even after the tools have stopped running.

</div>

<div class="indent" markdown="1">

These invisible particles get inhaled and cause tiny wounds and scarring to our lungs: each time this happens, it causes a very small amount of irreversible damage. The immediate effect is unnoticeable, but over long periods of time, this can result in significantly decreased lung capacity, and a number of other health issues.

</div>

<figure class="frame right" style="width: 300px"><img alt="Drill Press Sawdust Collection" loading="lazy" src="../assets/images/wiki/DrillPressSawdustCollection.jpg"/><figcaption><strong>Drill Press Sawdust Collection</strong></figcaption></figure>

This is such a big enough issue that the United States Department of Labor's Occupational Safety and Health Administration (OSHA) has issued [guidance and standards](https://www.osha.gov/wood-dust) about it. They also noted,

<div class="indent" markdown="1">

Wood dust becomes a potential health problem when wood particles from processes such as sanding and cutting become airborne. Breathing these particles may cause allergic respiratory symptoms, mucosal and non-allergic respiratory symptoms, and cancer.

</div>

Additionally, ornamental turning is usually done using woods which have a high probability of causing allergies and may even have some toxicity. Eric Meier has done a great job outlining this issue on his web site, [The Wood Database](https://www.wood-database.com/wood-articles/wood-allergies-and-toxicity/). The list he has compiled contains quite a few woods commonly used.

I strongly recommend that you use a vacuum system with the intake as close to the cutting action as possible. The picture to the right shows dust collection on a drill press, but the same approach can be done on the rose engine lathe. Mine is held in a [Noga arm](../NogaArm/)  which I move around to where it is most effective (but not intrusive).

An overhead air filtration is also recommended; something like the PowerMatic PM1200. There are other good ones, and I recommend you get such a machine when you can.

## [ELFOS](../ELFOS/) Controls

<span class="c-blue"> On the <strong>Preferences</strong> page</span>

1. <span class="c-blue"> Ensure Returns are set correctly.  </span> Typical setting is 15,000 for all axes.
2. <span class="c-blue"> Ensure the axis information is correct for the X &amp; Z axes</span>
   1. <span class="c-blue"> Distance/360 </span> ([Calculator](https://mdfre2.colvintools.com/ELFOSv3/Config-M3.html))
   2. <span class="c-blue"> Leadscrew Left or Right</span>
3. <span class="c-blue"> Ensure the configurable axes are set correctly </span> (Motor 3 & Motor 4)
   1. <span class="c-blue"> If using a Rosette Phaser/Multiplier, then for M3</span>
      1. <span class="c-blue"> Axial</span>
      2. <span class="c-blue"> Gear Ratio = 9</span>
   2. <span class="c-blue"> Set as appropriate for M3 and M4</span>
      1. <span class="c-blue"> Axial &amp; Gear Ratio, or</span>
      2. <span class="c-blue"> Linear</span>
         1. <span class="c-blue"> Distance/360 </span> ([Calculator](https://mdfre2.colvintools.com/ELFOSv3/Config-M3.html))
         2. <span class="c-blue"> Leadscrew Left or Right</span>

<span class="c-blue"> If using multiple axes (especially on Sync or MultiSync pages), for all axes but the Spindle:</span>

1. <span class="c-blue"> Set max speed set to 15,000</span>
2. <span class="c-blue"> Set speed slider to 100%</span>

*This allows for the spindle speed slider to set the speed for all axes.*

<span class="c-blue"> For the spindle, set the Max Speed as necessary.  5,000 is a recommended starting point.</span>

<span class="c-blue"> When using the Rose pattern, for X &amp; Z axes, set</span>

1. <span class="c-blue"> Max speed to 1,000-2,000</span>
2. <span class="c-blue"> Acceleration to 50,000</span>

## Center the Headstock

<table class="layout"><tr><td>
<div class="img imgonly" style="margin-left: auto; margin-right: auto; width: 200px; text-align: center; height: 200px;"> <img alt="" src="../assets/images/wiki/Centering1a.png"/></div>
<p><span class="darkgreen"> <strong>Headstock Rocking is Set Properly</strong></span>
</p></td><td>
<div class="img imgonly" style="margin-left: auto; margin-right: auto; width: 200px; text-align: center; height: 200px;"> <img alt="" src="../assets/images/wiki/Centering1b.png"/></div>
<p><span class="c-red"> <strong>Headstock Rocking is Skewed to the Near Side</strong></span>
</p></td><td>
<div class="img imgonly" style="margin-left: auto; margin-right: auto; width: 200px; text-align: center; height: 200px;"> <img alt="" src="../assets/images/wiki/Centering1c.png"/></div>
<p><span class="c-red"> <strong>Headstock Rocking is Skewed to the Far Side</strong></span>
</p></td></tr></table>

<u><strong>Note</strong>:</u> This step is only critical if you need to ensure the uniformity in a box's inside and outside surfaces. If you are not needing to do that, you may certainly skip to the next step, but this is a good idea regardless.

The steps outlined below ensure that the headstock rocks the same distance towards the far side as the near side. The diagrams shown on the below demonstrate the idea.

If the headstock rocks equally to both sides (as shown in the green above), then the planned rosette pattern will cut as expected. Conversely, if the headstock is set to rock unequally, (as shown in the red diagrams above), the pattern may be different than expected.

These instructions are for the MDF Rose Engine; if you are using a different machine, the parts used will be different, but the overall concept is the same.

To center the headstock's movement (rocking) as shown in the green diagram, follow the steps below. There are other methods, but this is my favorite and the easiest.

<table class="layout"><tr><td>
<figure class="frame right" style="width: 200px"><img alt="Centering Block in Use" loading="lazy" src="../assets/images/wiki/Centering3.png"/><figcaption><strong>Centering Block in Use</strong></figcaption></figure>
<ol><li><span class="c-blue"> Lock the headstock into a center position</span>
<ol style="list-style: lower-alpha;"><li> <span class="c-blue"> Drop the centering block into the space between the headstock and the base, on the far side of the headstock. </span>
</li><li> <span class="c-blue"> Then lightly hold the headstock against the block and drop the fading wedge down to hold the headstock in place.</span>
</li></ol></li></ol></td></tr><tr><td>
<figure class="frame right" style="width: 75px"><img alt="Rubber Alignment" loading="lazy" src="../assets/images/wiki/Centering2.png"/><figcaption><strong>Rubber Alignment</strong></figcaption></figure>
<ol><li value="2"> <span class="c-blue"> Set the rubber in place.</span>
<ol style="list-style: lower-alpha;"><li> <span class="c-blue"> Rotate the spindle until the rubber can be set to be at the midpoint of the rosette's overall amplitude.</span>
</li><li> <span class="c-blue"> Move the rubber forward to the halfway point and lock it down.</span>
</li></ol></li><li><span class="c-blue"> Unlock the headstock</span>
<ol style="list-style: lower-alpha;"><li> <span class="c-blue"> Raise the fading wedge and lock it into place</span>
</li><li> <span class="c-blue"> Remove the centering block</span>
</li></ol></li></ol></td></tr></table>

## Rosettes

<span class="c-blue"> Ensure the rosettes are</span>

1. <span class="c-blue"> The ones you want</span>
2. <span class="c-blue"> Phased correctly using a pin</span>
3. <span class="c-blue"> If using a rosette phaser/multiplier, held against the phaser/multiplier drive gear with a collet</span>

## Amplitude Adjuster

<span class="c-blue"> Ensure the amplitude adjuster</span>

1. <span class="c-blue"> Has the amplitude % set correctly </span> ([calculator](https://mdfre2.colvintools.com/ELFOSv3/Activity-AACalc.html))
2. <span class="c-blue"> Has the arms vertically aligned</span>
3. <span class="c-blue"> Is using the correct shape and style of rubber to follow the rosette</span>
4. <span class="c-blue"> If using only one rosette, ensure the outside vertical arm is held in place, back away from the spindle.</span>
5. <span class="c-blue"> If using two rosettes, ensure the projection of each vertical arm rubber is correct.</span>

## Rubbers

<span class="c-blue"> Ensure rubbers are</span>

1. <span class="c-blue"> If not using an amplitude adjuster, ensure the rubber is</span>
   1. <span class="c-blue"> The correct shape and style</span>
   2. <span class="c-blue"> Aligned with the rosette </span> (if not using an amplitude adjuster)
2. <span class="c-blue"> If using two rosettes, ensure the projection of each rubber is correct.</span>

## Object

<span class="c-blue"> Set the object in the chuck/collet and</span>

1. <span class="c-blue"> Align the object in the chuck/collet</span>
2. <span class="c-blue"> Ensure object is being held securely </span> (e.g., tighten the chuck/collet)
3. <span class="c-blue"> Ensure the adapter is held securely in place with a draw bar.</span>
4. <span class="c-blue"> Ensure the chuck/collet is secured to the adapter.</span>

### Aligning the Object in the Chuck

<div class="figure-stack right" style="width: 250px"><figure class="frame stacked"><img alt="Object Aligned Properly" loading="lazy" src="../assets/images/wiki/ObjectAlignedGood.png"/><figcaption><strong>Object Aligned Properly</strong></figcaption></figure><figure class="frame stacked"><img alt="Object Misaligned" loading="lazy" src="../assets/images/wiki/ObjectAlignedBad.png"/><figcaption><strong>Object Misaligned</strong></figcaption></figure></div>

After transferring an object from a "traditional" lathe to the rose engine lathe, there is a probability that it will not be radially or axially aligned (or both). Before making any cuts, ensure the alignment of the object whilst it turns slowly. A dial indicator is a great tool for this.

The bottom picture on the right is quite exaggerated but shows the idea of having the object misaligned.

If the rose engine's spindle has a Morse taper, and the chuck is held into place using a Morse taper adapter, then the object can be moved from one lathe to another and typically have very little misalignment. (This does assume you are not moving the object to a new chuck.) Another alternative is to use collet chucks.

<figure class="frame left" style="width: 250px"><img alt="Dial Indicator in Use" loading="lazy" src="../assets/images/wiki/DialIndicatorInUse.png"/><figcaption><strong>Dial Indicator in Use</strong></figcaption></figure>

Frankly, I find this the most tedious task and when first starting I sometimes wondered about the value, but it is very important. If it is not done, then the cuts on one side of the object will be different than the other side. And it will get worse the further the cuts are made from the headstock.

When using the dial indicator (held in a [Noga arm](../NogaArm/) or similar device), I aim for a runout as small as possible, but oftentimes it is difficult to get under 0.010". This may seem quite big, but it is hard to achieve if you do not have a [leveling chuck](../LevelingChuck/).

The picture to the left shows a dial indicator in use on a metal lathe. A similar approach would be used on the MDF rose engine lathe, though it is recommended that the measurements be made at the end furthest from the chuck / headstock.

## Slide for Tool Holding and Positioning

Follow the guidelines below based on the approach you are using.

### Cross Slide

1. <span class="c-blue"> Align the cross slide to be parallel to the spindle.  Usually this is parallel, but an angled cut may be desired.</span>
2. <span class="c-blue"> Ensure there is sufficient movement on the cross slide for the needed work</span>
   1. <span class="c-blue"> X axis</span>
   2. <span class="c-blue"> Z axis</span>
3. <span class="c-blue"> Ensure the slide is held securely to the bed (e.g., mag switches engaged)</span>
4. <span class="c-blue"> Ensure the cutter will not cut into the collet/chuck.</span>

#### Aligning the Cross Slide to the Spindle on the MDF Rose Engine

<figure class="frame right" style="width: 400px"><img alt="" loading="lazy" src="../assets/images/wiki/CrossSlideAlignment.png"/></figure>

For most operations in ornamental turning, the path followed by the cross slide (the pink line) needs to be aligned on the centerline of the spindle (the red line) as shown in the picture to the right.

This allows it to work the same as the cross slide on a metal lathe (though on a metal lathe, the cross slide is attached to the lathe's bed ways).

The most accurate way to do this is with a dial indicator measuring against a straight rod affixed to the spindle (e.g., in the chuck).

#### Note Regarding the Lindow-White Rose Engine

The directions for doing this on a Lindow-White rose engine are in the [Lindow Rose Engine Alignment Procedures](https://lindowroseengine.com/wp-content/uploads/2024/11/LRE-re-alignment-procedures.pdf), Section 4, pg. 1.

### Curvilinear Slide

1. <span class="c-blue"> Align the curvilinear slide to be parallel to the spindle.  Usually this is parallel, but an angled cut may be desired.</span>
2. <span class="c-blue"> Ensure there is sufficient movement on the cross slide for the needed work</span>
   1. <span class="c-blue"> X axis</span>
   2. <span class="c-blue"> Z axis</span>
3. <span class="c-blue"> Ensure the slide is held securely to the bed </span> (e.g., mag switches engaged)
4. <span class="c-blue"> Template:  Ensure</span>
   1. <span class="c-blue"> The correct template is used</span>
   2. <span class="c-blue"> The template is securely held in place</span>
5. <span class="c-blue"> Template Follower:  Ensure</span>
   1. <span class="c-blue"> The template follower is correct </span> (i.e., the correct size and shape)
   2. <span class="c-blue"> The template follower is securely held in place</span>
   3. <span class="c-blue"> The template follower is secure engaged with the template using either the weights or a spring.</span>

### Spherical Slide

1. <span class="c-blue"> Set the spherical slide so that the swing achieves the desired profile</span>
2. <span class="c-blue"> Ensuring that the swing path is not encumbered by other objects.</span>
3. <span class="c-blue"> Ensure the spherical slide is held securely to the bed </span> (e.g., mag switches engaged)
4. <span class="c-blue"> Set the spherical slide’s puller/pusher base (the part where the motor is mounted) at the correct position</span>
5. <span class="c-blue"> Ensure the spherical slide’s puller/pusher base will move the cutter through the complete path needed.</span>
6. <span class="c-blue"> Ensure the spherical slide’s puller/pusher base is held securely to the bed </span> (e.g., mag switches engaged)
7. <span class="c-blue"> Ensure the slide is held securely to the bed </span> (e.g., mag switches engaged)

### Artistic Note

If the desire is to cut along an angle, set the alignment thusly.

## Cutter of Choice

Based on the cutter you are using, the guidelines are below.

### Cutting Frame

1. <span class="c-blue"> For cutting frames not using the triangular, carbide cutters, ensure the cutter:</span>
   1. <span class="c-blue"> Is the one desired</span>
   2. <span class="c-blue"> Is at the desired projection for the needed diameter of swing</span>
   3. <span class="c-blue"> Is held in the correct rotational position</span>
   4. <span class="c-blue"> Is held securely</span>
2. <span class="c-blue"> Set the universal cutting frame’s rotation.</span>
   1. <span class="c-blue"> Usually, this is 0° from horizontal, but it could be different if desired</span>
   2. <span class="c-blue"> If not horizontal, ensure the rotation is the correct direction </span> ([calculator for dynamic rosette phasing](https://mdfre2.colvintools.com/ELFOSv3/Activity-RPMCalc.html))
3. <span class="c-blue"> Align the cutter vertically </span> (unless desired to be otherwise)
4. <span class="c-blue"> Ensure the cutting frame is held securely in the QCTP</span>

#### Choosing the Cutter to Use

<figure class="frame right" style="width: 300px"><img alt="Traditional Fly Cutters" loading="lazy" src="../assets/images/wiki/Cutters-Old.png"/><figcaption><strong>Traditional Fly Cutters</strong></figcaption></figure>

The cutter you use in a cutting frame drives what is achieved from the process.

The typical cutter is either a fly cutter cut to 60° or uses a carbide insert (also at 60°).

Other angles or shapes can be used, and the ones used for fly cutting are well documented in Holtzapffel's <cite>Turning and Mechanical Manipulation, vol. 5</cite>. Some examples of these are shown to the right.

If you have multiple cutting frames, chose the one with the shortest reach which will do the job. There is no need to use one with 6" of reach when much less will get the job done. The shorter one has fewer opportunities for introducing vibrational errors.

### Drilling Spindle

1. <span class="c-blue"> Ensure the cutter is held securely in the collet</span>
2. <span class="c-blue"> Align the cutter vertically (unless desired to be otherwise)</span>
3. <span class="c-blue"> Ensure the drilling spindle is held securely in the QCTP</span>

#### Additional Notes on the Drill Spindle

<figure class="frame left" style="width: 150px"><img alt="Cutter Edge Angle" loading="lazy" src="../assets/images/wiki/CutterEdgeAngle.png"/><figcaption><strong>Cutter Edge Angle</strong></figcaption></figure>

Drill spindles offer a different set of options, and the shape of the drilling bit matters quite a bit. Shapes used typically follow the conventions established for milling bits.

The shape of the cutting edge is especially important when using an eccentric cutting frame. The typical fly cutter is ground with a 60° angle; however, jewelers have shown that the angle needs to be >90° for the cut so that the light is reflected back to the viewer. Otherwise, it simply looks like a set of thick dark lines. 120° is fairly common.

If your intent is to cut [graining](../Graining/) lines, then <90° may be desired.

### Eccentric Cutting Frame

1. <span class="c-blue"> Ensure the cutter has the correct cutting angle </span> (e.g., 60°, 90°, 120°, etc.)
2. <span class="c-blue"> Ensure the ECF radius is correct </span> ([calculator for pearling](https://mdfre2.colvintools.com/ELFOSv3/Activity-Pearling.html))
3. <span class="c-blue"> Ensure the ECF is balanced</span>
4. <span class="c-blue"> If holding the ECF in a drilling spindle, see also notes above</span>

### Aligning the Cutter

<table class="layout" style="float: right; width: 300px; margin: 0 0 1em 1.5em;"><tr><td>
<div class="img" style="margin-left: auto; margin-right: auto; width: 125px; text-align: center;"> <img alt="" src="../assets/images/wiki/CutterAlignment2a.png"/> </div>
</td><td>
<div class="img" style="margin-left: auto; margin-right: auto; width: 125px; text-align: center;"> <img alt="" src="../assets/images/wiki/CutterAlignment2b.png"/> </div>
</td></tr><tr><td colspan="2" style="text-align: center;">
<p><strong>Cutter Aligned too High</strong>
</p></td></tr><tr><td>
<div class="img" style="margin-left: auto; margin-right: auto; width: 125px; text-align: center;"> <img alt="" src="../assets/images/wiki/CutterAlignment3a.png"/> </div>
</td><td>
<div class="img" style="margin-left: auto; margin-right: auto; width: 125px; text-align: center;"> <img alt="" src="../assets/images/wiki/CutterAlignment3b.png"/> </div>
</td></tr><tr><td colspan="2" style="text-align: center;">
<p><strong>Cutter Aligned too Low</strong>
</p></td></tr><tr><td colspan="2">
<div class="img" style="margin-left: auto; margin-right: auto; width: 250px; text-align: center;"> <img alt="" src="../assets/images/wiki/CutterAlignment4.png"/> </div>
</td></tr><tr><td colspan="2" style="text-align: center;">
<p><strong>Cutter Aligned Properly</strong>
</p></td></tr></table>

The cutter needs to be aligned on the centerline of the spindle as shown in the picture to the right. This can be achieved by moving the cutting frame (or drill spindle) up or down in the quick-change tool post.

You can test the cutter's alignment on the end of a piece and see how it matches up with the images of cuts to the right.

* <cite>When the cutter is aligned too high</cite> in the quick-change tool post, it will create a pattern as shown in the first row of pictures to the right.
* <cite>When the cutter is aligned too low</cite> in the quick-change tool post, it will create a pattern as shown in the second row of pictures.
* <cite>When the cutter is aligned properly</cite>, it will create a pattern as shown in the third row.

This is where the indexing function in the Control System for Multiple Stepper Motors comes in quite handy. Indexing the cuts 90° after each cut makes the alignment verification easy.

One recommendation is to affix a scrap of wood to the end of the object and make cuts into that. (It can be held there using double-sided tape.)

### Additional Notes

The directions for aligning the cutting frame and eccentric cutting frame are in the [Lindow Rose Engine Alignment Procedures](https://lindowroseengine.com/wp-content/uploads/2024/11/LRE-re-alignment-procedures.pdf). There are a number of references, so be sure to read the complete document.

### Artistic Note

Sometimes you may want the cutter to be below or above the axis of the spindle to achieve your desired artistic effect. In that case, this step is even more important, though your target position for the cutter will be different.

## Overhead Drive

1. <span class="c-blue"> Adjust the cables to be vertical for both X and Y axes</span>
2. <span class="c-blue"> Ensure the cables are not too slack, nor too taut</span>

### Adjusting the Overhead to be Vertical

<figure class="frame right" style="width: 250px"><img alt="Overhead Drive Alignment on an MDF Rose Engine" loading="lazy" src="../assets/images/wiki/OverheadDriveAlignment.png"/><figcaption><strong>Overhead Drive Alignment on<br class="clearboth"/>an MDF Rose Engine</strong> </figcaption></figure>

The overhead drive should be adjusted so that the drive cable has as vertical alignment as possible. The overhead drive cable is shown in the picture to the right in pink.

This only shows the view from the inboard side, but the alignment when viewed from the near side should be similarly aligned. In that case, the cable should be vertical when halfway thru the movement along the Z axis. So, it you are planning to move the cutting frame 2", then at 1", it should be vertical.

The last thing to check is that the tension on the overhead cable is right.

* Too much is not good, especially if you use the piston-style quick-change tool post as it can pull the cutting frame or drilling spindle up. (And, this will always happen at the worst possible time, destroying many hours of work.)
* Too little is also not good as it can allow the drive cable to "flop around" creating too much vibration in the cutting.
* This is also the reason you should keep the vertical distance short. Reduce the length of the cable if needed.

## Cutter

<div class="figure-stack right" style="width: 300px"><figure class="frame stacked"><img alt="Cutting to the Left" loading="lazy" src="../assets/images/wiki/CuttingDirectionLeft.png"/><figcaption><strong>Cutting to the Left</strong> </figcaption></figure><figure class="frame stacked"><img alt="Cutting to the Right" loading="lazy" src="../assets/images/wiki/CuttingDirectionRight.png"/><figcaption><strong>Cutting to the Right</strong> </figcaption></figure></div>

1. <span class="c-blue"> Ensure the cutter is being turned in the correct direction.  If not, reverse the overhead drive.</span>

<div class="indent" markdown="1">

**<u>Note</u>:** If you are not using a stepper motor to automate the movement of the cutter (e.g., on the Z, X, or B axis), then you can skip to the next step.

</div>

<div class="indent" markdown="1">

When cutting with a spinning cutter, just as on a router, it is important to always cut downhill. On a rose engine lathe, this invariably leaves the smoothest surface.

</div>

<div class="indent" markdown="1">

Based on the cutter's rotational direction (the blue arrow), the cutting frame's movement (the red arrow) should be set accordingly to accommodate down-hill cutting.

</div>

<div class="indent" markdown="1">

This is traditionally an advantage for using a fly cutter over carbide inserts, as a fly cutter's direction of rotation can be reversed.

</div>

1. <span class="c-blue"> Set the speed for the cutter (too fast will burn certain woods, especially on the end grain)</span>

<div class="indent" markdown="1">

When I was getting started with ornamental turning, I asked how fast the cutter should be spun. The gentleman responded, "I run it as fast as I can without burning the wood."

</div>

<div class="indent" markdown="1">

It is common to use a variable speed motor like the midi lathe conversion kit from Penn State Industries for the overhead drive. To drive the belt, it is also common to use a multi-step pulley, with the pulley sizes at 4", 3", and 2" diameter. Based on that, the 4" pulley is used most often, and the 2" one almost never.

</div>

<div class="indent" markdown="1">

General ideas are:

</div>

<div class="indent" markdown="1">

\* low density woods (like walnut) - run the cutter at maximum speed

</div>

<div class="indent" markdown="1">

\* high density woods like ironwood - run the cutter at medium speed

</div>

<div class="indent" markdown="1">

\* end grain on woods prone to burning (like maple) - run the cutter at slower speed

</div>

<div class="indent" markdown="1">

Additional notes regarding materials used in ornamental turning are captured in the [materials section](../Materials/) of this site.

</div>

## Vacuum

<span class="c-blue"> Set the vacuum inlet so that</span>

1. <span class="c-blue"> It does not interfere with movement of the slide</span>
2. <span class="c-blue"> Is best able to collect most of the dust coming off the cutter</span>

## Lighting

<span class="c-blue"> Set the lights so that</span>

1. <span class="c-blue"> They do not interfere with movement of the slide</span>
2. <span class="c-blue"> They provide for maximum visibility of the cutting activity</span>
3. <span class="c-blue"> They do not shine up into the operator’s eyes</span>

## Re-check that everything is locked down

1. <span class="c-blue"> Draw bar for work holding</span>
2. <span class="c-blue"> Chuck/collet to the adapter</span>
3. <span class="c-blue"> Object in the chuck/collet</span>
4. <span class="c-blue"> Slide (i.e., mag switches)</span>
5. <span class="c-blue"> Tool holder in QCTP</span>

OK, this may seem unnecessary to state, but we speak from experience. We've all had a time when we thought we were ready to go, only to find out something wasn't right somewhere down the line.

The most common problem I've encountered is to not have the cutting frame well secured in the quick-change tool post, and the cutting frame inched its way up as the cutting goes along. But I've also had the problem where the MagSwitches were not engaged. This too became problematic at some point.

So, take the time to check to be sure everything is secured well before kicking off the cutting.

## Make a Test Cut

Even when you think everything is perfect and ready to go, doing a test cut is something I like to do. This comes in one of these forms:

1. <span class="c-blue"> When cutting down to the final form, check the pattern as you go to ensure it looks the way you envisioned. </span> This is especially useful to ensure
   * You are using the right shape for your cutter's cutting edge, and
   * The radius of the cutting tool is right.
2. <span class="c-blue"> If this is the first time you are making the object, make one out of a different (much less expensive) wood. </span> This prototype will let you
   * ensure the final form is what you want,
   * ensure the sequence of cuts is the right way to approach the final form (at times I have reversed the sequence of cutting),
   * ensure the approaches to the cuts is best (i.e., that the way you are holding the cutting frame relative to the object is best), and
   * document the work holding.

## More Information

#### Books and Papers

* A printable copy of these startup activities is in <cite>[The Ornamental Turner's Handy Book](https://rosetta.colvintools.com/Documents/OTHB.pdf)</cite>.
* The [Lindow Rose Engine Alignment Procedures](https://lindowroseengine.com/wp-content/uploads/2024/11/LRE-re-alignment-procedures.pdf) document is also quite useful.
