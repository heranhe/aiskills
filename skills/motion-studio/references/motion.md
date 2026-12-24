# Motion you can measure

## Reading `motion.py`

- **Sudden speed change:** speed or direction jumped inside one frame by more than a quarter of the top speed.
  Real things do that only when they hit something. If it is a hit, add its time to `hits`. If not, the curve has a corner:
  use an ease with zero speed and zero acceleration at both ends, or blend two moves over 6 to 12 frames.
- **Peak jerk:** how fast acceleration changes. There is no magic limit. Compare versions: heavy things need a low number,
  a snap needs one short peak. Many equal peaks in a row mean shaking.
- **Contact slide:** the foot, wheel patch or hand moved while it should hold. List the seconds in `contacts`. For a wheel,
  probe the hub too and compare distance travelled with radius times angle.
- **Loop seam:** the gap is the position error, the speed change is what the eye sees as a hiccup. Fix both.

If a track moves by a few pixels and stops, its top speed is small and every change looks big in percent. Look at the
time it reports before you "fix" anything.

## Weight

| Feels heavy | Feels light |
|---|---|
| slow start, then hard to stop | fast start, stops fast |
| small overshoot, long settle | clear overshoot, quick settle |
| other things react: dust, floor, camera | nothing around it cares |
| rotation lags behind the push | rotation is instant |

## Timing that reads

- A hit lands in 1 to 3 frames. The reaction takes 8 to 20.
- Neighbours start 2 to 4 frames apart. All at once looks like a template, more than 6 looks slow.
- Give the eye one place to look per moment. When the hero moves, the background rests.
- After something big, hold. A rest of 0.3 to 0.6 s makes the next hit stronger.
- A line of text needs about 0.3 s per word, plus 0.5 s.

## Physics and film

Simulate at 120 to 1200 steps per second depending on speed and stiffness, store poses at film fps, play them by `t`.
When a simulation does the right thing at the wrong moment, change start values, not the result. Tune one value per run
and write down what you tried.
