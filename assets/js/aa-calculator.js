/* Amplitude Adjuster Calculator (pages/AmplitudeAdjusterCalculator.md).

   Works as you type, both ways: whichever of the two boxes, Amplitude or Rubber
   Distance Down, was typed in last is kept, and the other is worked out from it.

     H = Headstock Lever Arm Length    A = AA Lever Arm Length
     R = Rubber Distance Down          P = amplitude, as a fraction (1 = 100%)

     R = H A (1 - P) / (H - A P)       P = H (A - R) / (A (H - R))

   The rubber has to bear on the adjuster's arm above both pivots, so R can be no
   more than A, and must be less than H. That puts P from 0 up to (not including)
   H/A when the adjuster's arm is the shorter, and above H/A when it is the longer. */
(function () {
  "use strict";

  var MM_PER_INCH = 25.4;

  function $(id) { return document.getElementById(id); }
  var H = $("aa-h"), A = $("aa-a"), P = $("aa-p"), R = $("aa-r");
  if (!H || !A || !P || !R) return;
  var message = $("aa-message");
  var from = P;                          /* the box typed in last */

  /* Rounded for show, without a trailing ".0", and never "-0". */
  function show(n, places) { return String(Number(n.toFixed(places)) + 0); }

  function millimeters(id, inches) {
    $(id).textContent = inches === null ? "–" : (inches * MM_PER_INCH + 0).toFixed(1);
  }

  /* The number in a box, or null if it is blank or isn't a number. */
  function read(box) {
    var n = box.value.trim() === "" ? NaN : Number(box.value);
    return isFinite(n) ? n : null;
  }

  /* Returns { p, r, note } or { problem }. p is a percentage. */
  function work(h, a, p, r) {
    if (h === null) return { problem: "Enter the Headstock Lever Arm Length." };
    if (h <= 0) return { problem: "The Headstock Lever Arm Length must be more than 0." };
    if (a === null) return { problem: "Enter the AA Lever Arm Length." };
    if (a <= 0) return { problem: "The AA Lever Arm Length must be more than 0." };
    if (h === a) {
      return { problem: "The two lever arms are the same length, so the amplitude is always 100%, " +
                        "wherever the rubber is. They must be different for the adjuster to work." };
    }
    var limit = 100 * h / a, note = "";

    if (from === P) {
      if (p === null) return { problem: "Enter the amplitude you want, as a percentage." };
      if (p < 0) return { problem: "The amplitude can't be less than 0%." };
      if (a < h && p >= limit) {
        return { problem: "With these lever arms, the amplitude must be less than " + show(limit, 1) + "%." };
      }
      if (a > h && p <= limit) {
        return { problem: "With these lever arms, the amplitude must be more than " + show(limit, 1) + "%." };
      }
      r = h * a * (1 - p / 100) / (h - a * p / 100);
    } else {
      if (r === null) return { problem: "Enter the Rubber Distance Down." };
      if (a < h && r > a) {
        return { problem: "The rubber can't be lower than the adjuster's pivot point: enter " +
                          show(a, 3) + " in or less." };
      }
      if (a > h && r >= h) {
        return { problem: "The rubber must be above the headstock's pivot point: enter less than " +
                          show(h, 3) + " in." };
      }
      p = 100 * h * (a - r) / (a * (h - r));
    }

    if (r === a) {
      note = "The rubber is level with the adjuster's pivot point, so the rosette has no effect.";
    } else if (r < -a) {
      note = "The rubber is a long way above the spindle. Check that your adjuster can reach that far.";
    } else if (r < 0) {
      note = "The distance is negative, so the rubber is above the spindle.";
    }
    return { p: p, r: r, note: note };
  }

  function calculate() {
    var h = read(H), a = read(A), p = read(P), r = read(R);
    var to = from === P ? R : P;
    var result = work(h, a, p, r);
    var ok = !result.problem;

    to.value = !ok ? "" : to === R ? show(result.r, 2) : show(result.p, 1);

    from.parentNode.classList.remove("aa-result");
    to.parentNode.classList.add("aa-result");

    millimeters("aa-h-mm", h);
    millimeters("aa-a-mm", a);
    millimeters("aa-r-mm", ok ? result.r : from === R ? r : null);

    message.textContent = result.problem || result.note;
    message.className = ok ? "aa-message" : "aa-message aa-problem";
  }

  [H, A, P, R].forEach(function (box) {
    box.addEventListener("input", function () {
      if (box === P || box === R) from = box;
      calculate();
    });
  });

  calculate();
})();
