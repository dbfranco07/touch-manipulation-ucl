# E2 — control rate: a null on success, a 4.5x spread on the reported metric

```
uv run experiments/leap/e2_control_rate.py --csv
```
Data: [`02-control-rate.csv`](02-control-rate.csv) — 48 conditions
(6 control rates x 2 latencies x 4 close speeds).

## The question

`docs/hardware/hands.csv` records LEAP's `control_freq_hz` as `unclear`. The
menagerie model integrates at 500 Hz and invites you to write `data.ctrl` every
step; the real hand is 16 Dynamixel XC330 servos on one RS485 chain behind a
single U2D2. Is that `unclear` a harmless gap or a load-bearing one?

## First, the cell is answerable — from a config file, not a paper

`LEAP_Hand_Sim/leapsim/cfg/task/LeapHandRot.yaml` sets `controlFrequencyInv: 6`
against `dt: 0.0083333`, i.e. **120 Hz simulation / 6 = 20 Hz control**.

That is a **25x gap** from the rate the menagerie model's 500 Hz timestep invites,
and it appears in no paper table, no datasheet and no product page — only in the
released training config. This is a concrete instance of the notebook's finding
#2 ("the field publishes what a hand looks like, not what you can command it to
do"): the number exists, it is just not published anywhere a survey coder would
look. **Recommend updating `hands.csv` `control_freq_hz` from `unclear` to 20 with
a new source key for the repo config, and logging it as a borderline case in
`inclusion-criteria.md` — a value that is public but not *published*.**

## Result: no effect on grasp success

**48 of 48 conditions retained the cube**, down to 20 Hz control with 100 ms of
added latency and a 40 ms commanded close. The only monotone signal is joint
tracking error:

| commanded close time | rms tracking error across rate/latency (rad) |
|---|---|
| 1.00 s | 0.0685 → 0.0993 |
| 0.30 s | 0.0776 → 0.1439 |
| 0.10 s | 0.0888 → 0.1736 |
| 0.04 s | 0.0773 → 0.1832 |

This is the expected result and worth stating plainly: **an open-loop,
quasi-static grasp is rate-insensitive by construction.** A zero-order hold on a
slowly-varying target is nearly the target, so decimating the controller costs
almost nothing. Control bandwidth becomes load-bearing when there is feedback to
delay or fast motion to quantise — neither of which a scripted close has. We
report this as a null rather than dressing it up.

Latency dominates rate: at a fixed 0.04 s close, going 500 Hz → 20 Hz at zero
latency barely moves the error, while adding 2 control periods of latency roughly
doubles it.

## The actual finding: the reported metric moves anyway

Across the 48 conditions that **all** succeeded and would all be written up as
"grasp succeeded", the simulated pull-out force ranges

> **5.20 N to 23.48 N — a 4.5x spread**

bracketing the LEAP paper's single published figure of 19.5 N. Nothing about the
hand, object, scene or commanded trajectory differed; only the control rate,
actuation latency and close speed, none of which any LEAP-based paper we have
coded reports.

So the honest reading is not "control rate matters" or "control rate does not
matter". It is: **a binary success metric hides it, and any continuous metric
picks it up.** That is an argument for the survey coding continuous outcomes
where papers offer them, and it pairs directly with [E3](03-touch-sensitivity.md),
which finds the same pattern for tactile.

## Caveats

- One object, one grasp, open-loop. A closed-loop policy would likely show real
  rate sensitivity; we did not train one and do not claim otherwise.
- Latency is modelled as a pure command delay. Real Dynamixel chains also have
  jitter and per-servo read/write asymmetry, neither of which is here.
- The pull-out spread is partly contact-solver noise, not purely a timing effect.
  We have not separated the two, and the 4.5x figure should be read as "this much
  variation exists between nominally identical runs", not "timing causes 4.5x".
