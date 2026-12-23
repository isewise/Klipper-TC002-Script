# Changelog

Each release on GitHub and the AWTRIX Hub. The newest is at the top.

## 1.2.0 – 2026-12-23

The new alerts and displays are off until you turn them on.

- **Bed cooled down:** after a print, "BED COOL" tells you when the bed is
  down to a temperature you choose, so you know when to take the part off.
  In case you were out of the room, it comes back every 3 minutes for 15
  minutes after that; **Repeat bed alert for** changes how long, and 0
  alerts once.
- **Chamber temperature:** for enclosed printers with a chamber sensor. It
  shares the temperature page with the finish time and shows during
  preparation, so you can follow a heat soak. **Chamber warm** adds an alert
  when the chamber reaches the temperature you set. A chamber heater's
  target shows while it heats up ("CHAMBER 36/50C"), also a BIQU Panda
  Breath beside a chamber sensor, as on a Snapmaker U1.
- **Alert at layers:** enter layers such as "12, 40" and get an alert as
  each one starts, for a magnet insert or a colour change. The list is for
  one print and clears itself when that print ends. The new "layer"
  Preview state tests it with the select button.
- **Icons:** in the Expressive look, "BED COOL" and "CHAMBER READY" have an
  animated icon: the bed turning from orange to blue, and the printer
  warming up, each ending in a green check.
- **Repeat pause alert:** a paused print reminds you every few minutes until
  it resumes.
- **Moonraker API key:** for printers that refuse the clock. Trusting the
  clock in `moonraker.conf` is still the safer way: the key is stored as an
  ordinary setting, and anyone who can open the clock's web page can read it.
- **Spoken alerts:** a new switch. Alerts that play a sound say what
  happened instead – "Layer 25 is starting", "The bed has cooled down to 35
  degrees" – starting with the printer label if there is one. Progress
  alerts add the time left ("About 1 hour 2 minutes left"), and a finished
  print says how long it took and the filament it used. **Alert sounds**
  still decides which alerts make a sound. A clock without a voice plays
  the melody. The voice reads the label as a word, so some labels sound
  odd: "U1" comes out as "a 1".
- **Fixed: a quiet fireworks chime.** The fireworks played their sound at
  the clock's **Apps** volume, every other alert at the **Alerts** volume.
  With Apps turned lower than Alerts, "PRINT DONE" and the progress alerts
  now come as a plain alert with its sound, like the others. With the two
  volumes equal, or alert sounds off, the fireworks stay.
- **Fixed: the finish screen's print time** came from the reading before
  the print ended, up to one refresh short. It now uses the final one.

## 1.1.0 – 2026-12-16

- **More than one printer:** install the script once per printer and give
  each copy a **Printer label** (a new setting), such as "U1". Alerts then
  say which printer they are about – "PRINT PAUSED - U1" – and so do the
  fireworks, the preparation steps, the print pages and the finished, error,
  offline, paused and idle screens.
  Without a label, everything stays as it was.

## 1.0.1 – 2026-11-17

- **Fireworks for black and dark filaments:** black and grey prints now
  burst in silver instead of a dark grey you could barely see, and other
  dark colours (navy, forest green, brown) are brightened for the bursts.
  Swatches and head colours are unchanged.
- **Confetti** now uses every colour of a four-colour print; the fourth
  colour was left out before.

## 1.0.0 – 2026-11-17

First release on the AWTRIX Hub.

- **Before the first layer:** shows what the printer is doing – heating,
  homing, gantry levelling, a live map of the bed mesh as it is probed
  (including KAMP's adaptive mesh), heat soak, the purge line.
- **While printing:** layer and percentage, an ETA that learns from the
  print's real pace, the finish time, temperatures, every head at once on
  multi-head printers (up to 16), the file and the active filament.
- **Alerts:** fireworks in your filament's colours when a print finishes
  (on by default), print failed, paused or out of filament, first layer /
  50% / 90%, tool changes, printer lost mid-print. Sounds are optional.
- **Between prints** (optional): printer state and temperatures – or why
  Klipper isn't ready (printer switched off, shutdown, error).
- Works with any Klipper printer with Moonraker; tested on a Snapmaker U1
  and a Klipper Ender 3 with a BLTouch and KAMP. AFC and Happy Hare
  support is new – feedback welcome.
