# Klipper Dashboard for AWTRIX NG (Ulanzi TC002)

**[Install from the AWTRIX Hub](https://awtrix.de/script/XyFadk4KssPL)** · [Releases](https://github.com/isewise/Klipper-TC002-Script/releases) · [Changelog](CHANGELOG.md)

Keeps an eye on your Klipper printer for you. Glance at the clock and you
see what the printer is doing before the first layer – heating, homing, the
bed mesh filling in point by point – then the layer, an ETA you can trust,
and every head's temperature. When the print is done, fireworks go off in
your filament's colours. It is built for multi-head printers (tool changers,
IDEX, Snapmaker U1, 8- and 9-head machines) and is just as at home on a
single-head Ender.

![A print from heating to fireworks](docs/media/overview.gif)

## What it shows

- **While printing:** layer and percentage, ETA and finish time, the active
  head's and bed temperatures, every head's temperature on multi-head
  printers, the file name, the active tool's material and filament use.
- **Before the first layer:** what the printer is doing – heating, homing,
  gantry levelling, bed mesh (with a live map of the probe points), heat
  soak, priming – instead of a 0% bar.
- **Alerts** (each optional): print finished (on by default, with fireworks
  in the print's filament colours), failed, paused or out of filament,
  progress milestones (first layer, 50%, 90%), layers you choose, tool
  changes, printer lost mid-print, bed cooled down after a print, chamber
  warm. A pause can repeat until the print resumes, and the bed alert for 15
  minutes. Three sound levels: off, failures only, or all, and spoken alerts
  on a clock with a voice.
- **Chamber temperature** (optional): on the temperature page and while
  preparing, for printers with a chamber sensor.
- **After a print:** a finish screen with the print time for 10 minutes.
- **Between prints** (optional): printer state, temperatures and the last
  job – or why Klipper is not ready (printer off, shutdown, error).
- **Several printers** (optional): install the script once per printer and
  give each copy a label, such as "U1", so alerts and screens say which
  printer they are about. [How to set it up](#more-than-one-printer).

| | |
|---|---|
| ![Preparation on a real Ender 3: heating, homing, the KAMP bed mesh filling in, the purge line](docs/media/preparation.gif) | ![The print pages: progress, temperatures, every head, file, material, printer scene](docs/media/printing.gif) |
| Before the first layer – recorded from a real Ender 3 with a BLTouch and KAMP | While printing – the pages take turns |
| ![Fireworks in the print's filament colours, then the finish screen](docs/media/finished.gif) | ![The 50% progress alert](docs/media/milestone.gif) |
| Print finished | A progress alert |
| ![CHAMBER READY with its icon, warm air rising in the printer, while the nozzle heats](docs/media/chamber.gif) | ![BED COOL with its icon, the bed turning from orange to blue, after the finish screen](docs/media/bed_cool.gif) |
| Chamber warm, while the printer prepares | Bed cooled down after a print |
| ![The LAYER 25 alert scrolling over the print pages](docs/media/layer.gif) | ![The PRINT PAUSED alert, then the paused print's page](docs/media/paused.gif) |
| An alert at a layer you chose | A paused print |

![Other screens: preparing, nozzle heating, homing, priming, paused, filament out, error, idle, printer lost, 9 heads](docs/media/screens.png)

### Accuracy notes

- Progress and ETA use your slicer's time-based progress (`M73`) when the
  file has it – OrcaSlicer and its forks, PrusaSlicer and Bambu Studio write
  it by default. Otherwise progress comes from the G-code's position in the
  file, excluding thumbnails and the settings block.
- Layer numbers come from the slicer when its printer profile sends them to
  Klipper (`SET_PRINT_STATS_INFO`). Many profiles do not – OrcaSlicer's stock
  Creality profiles, for one – and then, like Mainsail and Fluidd, the
  script works the layer out from the nozzle height and the file's layer
  height.
- Filament colours and materials come from the slicer, or from the printer
  itself when it reports what is loaded (Snapmaker U1, AFC, Happy Hare).

## Requirements

- Ulanzi TC002 running AWTRIX NG.
- A Klipper printer with Moonraker reachable from the clock on your network.
  The clock only reads from Moonraker; it never sends commands.

## Setup

1. Install the script from the [AWTRIX Hub](https://awtrix.de/script/XyFadk4KssPL), or import `KlipperDashboard.ax`
   from this repository on the **Scripts** tab of the AWTRIX web UI. The Hub
   is the better choice: see [Updates](#updates).
2. Open **Apps**, press the gear button on **Klipper Dashboard**, and enter
   your printer's **IP address**. The clock cannot look up names such as
   `voron.local`, so give the printer a fixed address in your router (a DHCP
   reservation). Port **7125** is Moonraker's own port; **80** also works
   when Mainsail or Fluidd serves your printer. Everything else is optional:
   see [Settings](#settings).
3. Start a print. The app joins the rotation when a print starts and leaves
   it afterwards (or stays, with **Show when idle**).

### Updates

Install from the AWTRIX Hub if you can. The clock can then update the script
for you: on the **Scripts** tab, press **Check for updates**, open the script
and press **Update script**. Your settings are kept. A script imported from a
file never gets updates; to update it, import the new version yourself.

This only works as long as you have not edited the script. AWTRIX never
overwrites a script you changed: it offers to install the new version as a
separate script instead. If you change one of the
[options in the script](#options-in-the-script), that copy no longer gets
Hub updates.

### More than one printer

Install the script once per printer. Each copy has its own settings and
takes its own turn on the clock.

1. On the **Scripts** tab, rename the copy you have, for example to
   `KlipperU1`. It keeps its settings. Without this step, the second install
   would replace the first.
2. Install the script again, the same way as the first time.
3. In each copy's settings, enter that printer's address and a **Printer
   label** of up to 12 characters, such as `U1` or `Ender`. The **Apps** tab
   lists every copy as "Klipper Dashboard"; open the settings to see which
   printer a copy belongs to.

**Give every copy a label.** Without one, all copies show the same "PRINT
PAUSED" and you cannot tell which printer needs you. With one, alerts read
"PRINT PAUSED - U1", and the label also appears on the fireworks, the
preparation steps, the print pages and the finished, error, offline, paused
and idle screens.

Short labels work best. Two or three characters fit beside the other details
almost everywhere. A longer label takes turns with the details, and while
printing it may only fit on the file page, where it replaces the ETA. The
all-heads page has no room for a label.

If two prints finish within a few seconds of each other, the second one's
fireworks replace the first's; both finish screens still follow.

### Preview

To see every screen without printing, turn on **Preview without printing**
and pick a **Preview state**. See [Advanced](#advanced).

## Settings

Open **Apps** in the AWTRIX web UI and press the gear button on **Klipper
Dashboard**. The settings are in five groups, described below in the same
order as on the clock. Saving them restarts the script.

A few rarely changed values aren't on the settings page. They're in the
script itself: see [Options in the script](#options-in-the-script).

### Connection

**Printer IP address** (empty) – Moonraker's IP address, without `http://`,
for example `192.168.1.50`. This is the only setting you must fill in. The
clock cannot look up names such as `voron.local`, so give the printer a fixed
address in your router (a DHCP reservation).

**Moonraker port** (7125, 1–65535) – 7125 is Moonraker's own port. 80 also
works when Mainsail or Fluidd serves your printer.

**Printer label** (empty, up to 12 characters) – a short name for the
printer, such as `U1` or `Ender`. Alerts end with it ("PRINT PAUSED - U1"),
the screens show it, and spoken alerts start with it. You only need one if
you run the script for [more than one printer](#more-than-one-printer).

**Moonraker API key** (empty) – leave this empty unless the **Log** tab says
Moonraker refused access. Read [Moonraker API key](#moonraker-api-key) before
using it.

**Refresh interval** (8 s, 3–60 s) – how often the clock asks the printer for
news during a print. Shorter makes the screen and alerts react faster, and
sends more requests.

**Idle refresh interval** (30 s, 10–300 s) – how often it asks between prints,
or while the printer is off. Keeping this longer leaves the clock's shared
connection free for other apps. A new print is noticed at the next refresh.

#### Moonraker API key

You only need this if the **Log** tab says "Moonraker refused access". First
try [trusting the clock](#troubleshooting) instead: it is safer.

The key gives full control of your printer, and the clock cannot protect it:
AWTRIX only guards keys that go to an address fixed in the script, and every
printer's address is different. The key is stored as an ordinary setting, so
anyone who can open the clock's web page can read it, and it travels over your
network unencrypted. If you use it, turn on the login for the clock's web page
and treat the clock's backups as private.

To find the key, open `http://<printer address>:7125/access/api_key` in a
browser on a computer Moonraker trusts and copy the text between the quotes
after `"result":`. Or run `~/moonraker/scripts/fetch-apikey.sh` on the
printer's computer.

Leave the setting empty if you don't need it: Moonraker refuses a wrong key
even from a clock it trusts.

### Display

**Look** (expressive) – how lively the screens are:

| Look | What you get |
|---|---|
| minimal | Still screens. "Print finished" and the progress alerts are plain alerts, without fireworks |
| standard | A glow runs along the progress bar, pages slide into each other, and fireworks for a finished print and the progress alerts |
| expressive | All of standard, plus a drawing for each preparation step, a printer-scene page, and animated icons on the BED COOL and CHAMBER READY alerts |

**Progress color** (green, #33EE88) – the colour of the progress bar and of
the progress alerts' fireworks.

**Seconds per page** (3 s, 2–12 s) – while printing, the pages take turns at
this pace: progress, temperatures, every head (on printers with more than
one), file, material, and the printer scene in the Expressive look. The app
stays on the clock for one full round. Press select to go to the next page
yourself.

**Material page** (on) – a page with the active tool's material and the
filament the print has used so far.

**Chamber temperature** (off) – for enclosed printers with a chamber sensor:
adds the chamber to the temperature page and to the preparation screen. See
[Chamber sensors](#chamber-sensors) for what the script looks for. The
**Chamber warm** alert works without this.

**Show when idle** (off) – off, the app joins the clock's rotation when a
print starts and leaves it after the finish screen. On, it stays between
prints and shows the printer's state, temperatures and the last job, or why
Klipper isn't ready (printer off, shutdown, error).

**Tool labels** (klipper) – how heads are named on the screens and in alerts.
**klipper**: T0, T1, T2…, as Klipper numbers them. **head**: H1, H2, H3…, for
printers that number their heads from 1, such as the Snapmaker U1.

**Filament units** (meters) – how the material page shows filament use.
**meters**: the length used and planned. **grams**: the weight, from the
slicer's figure when the file has one, otherwise estimated from the length
for 1.75 mm PLA. **alternate**: switches between the two on each visit to the
page. Spoken alerts give grams only when this is set to grams.

### Progress

**Show preparation stages** (on) – before the first layer, show what the
printer is doing (heating, homing, levelling, the bed mesh filling in, heat
soak, priming) instead of a 0% bar.

**ETA calculation** (adaptive) – **adaptive** starts from the slicer's
estimate and blends in the pace the print actually runs at, once enough of
it has run. **slicer** shows the slicer's estimate as it is. See
[accuracy notes](#accuracy-notes) for where the progress comes from.

### Alerts

Alerts pop up over whatever the clock is showing, then the clock carries on.
Pressing select dismisses one. Each alert is optional.

**Print finished** (on) – fireworks in the print's filament colours, then
the finish screen with the print time, which stays in the rotation for 10
minutes. In the Minimal look it's a plain "PRINT DONE" alert.

**Print failed** (off) – "PRINT ERROR" when Klipper reports an error during
a print. Cancelled prints never alert.

**Print paused or filament out** (on) – an alert when the print pauses. It
says "FILAMENT OUT" when Klipper's message mentions a runout, "CHECK
FILAMENT" when a filament sensor went empty just before the pause, and
"PRINT PAUSED" otherwise.

**Repeat pause alert** (0 min, 0–60 min) – repeats the pause alert this often
until the print resumes. 0 alerts once. Needs **Print paused or filament
out** to be on. The reminders use the same sound as the pause alert, at
night too.

**Bed cooled down** (0 °C, 0–60 °C) – after a print you were following ends,
the clock shows "BED COOL" once the bed is down to this temperature. 0 turns
it off. 35 °C is a good start: on a Snapmaker U1, a 65 °C bed took about 30
minutes to get there. In the Expressive look the alert has an animated icon:
the bed turns from orange to blue, then a green check.

**Repeat bed alert for** (15 min, 0–60 min) – the BED COOL alert comes back
every 3 minutes for this long, counted from the first alert. 0, 1 or 2
alerts once. It stops early when a new print starts, the bed heats again or
the printer is switched off. With **Alert sounds** on **all**, each one
plays the sound, at night too.

**Chamber warm** (0 °C, 0–80 °C) – "CHAMBER READY" when the chamber has
warmed up to this temperature. 0 turns it off. It needs a chamber sensor
(see [Chamber sensors](#chamber-sensors)). It appears once per warm-up, also
when you preheat before starting the print, but only after the clock saw the
chamber colder: a chamber still warm from the last print gives no alert.
Pick a value your chamber reaches: a Snapmaker U1 printing PLA went from
21 °C to about 31 °C by the first layer and 43–47 °C late in the print. In
the Expressive look the alert has an animated icon: warm air rising in the
printer, then a green check.

**Alert at layers** (empty) – one or more layers, such as `12, 40`, entered
before or during a print. "LAYER 12" appears as layer 12 starts. The list is
for that print only: it clears itself when the print ends, finished, failed
or cancelled. Layers already printed when you enter them never alert. The
clock cannot pause the printer: if you need the print to stop, add a pause
at that layer in your slicer, and the clock then shows the pause alert too.
On a printer that does not report layers, the layer is worked out from the
nozzle height and can be off by one.

**Progress alerts** (off) – alerts as the print goes on. **first_layer**: when
the first layer is done. **half**: at 50%. **half_ninety**: at 50% and 90%.
**all**: all three. In the Standard and Expressive looks they come with
fireworks in the progress colour.

**Tool changes** (off) – a short, silent alert with the new tool and its
material, such as "T1 PLA".

**Printer lost mid-print** (off) – when the printer stops answering during a
print you were following, after 3 failed refreshes: a "PRINTER OFFLINE"
alert, and a LINK LOST screen that stays in the rotation for up to 30
minutes. Never while the printer is idle.

**Alert sounds** (off) – which alerts play a sound:

| Alert | failures | all |
|---|---|---|
| Print failed, paused, filament out, pause reminders | yes | yes |
| Alert at layers | yes | yes |
| Print finished, progress alerts, bed cooled down, chamber warm | – | yes |
| Tool changes, printer lost mid-print | – | – |

**Spoken alerts** (off) – the alerts that play a sound say what happened
instead: "Layer 25 is starting", "The bed has cooled down to 35 degrees".
Progress alerts add the time left once it is known: "The print is half done.
About 1 hour 2 minutes left." A finished print says how long it took and the
filament it used: "Print finished in 2 hours 1 minute, using 7.6 meters of
filament", in grams when **Filament units** is set to grams. **Alert sounds**
still decides which alerts make a sound, so with it on **off** nothing is
spoken. With a printer label the sentence starts with it: "U1. Print
paused." The voice reads the label as it reads any word, so some labels
sound odd: "U1" comes out as "a 1". A clock without a voice plays the melody,
as before. The sentences are in English; a clock with a voice pack for
another language reads them with that voice.

**Sound volume** – alert sounds play at the **Alerts** volume of the clock's
mixer (**Audio** tab). The fireworks are drawn by the app, and the app's own
sounds play at the **Apps** volume. When Apps is set lower than Alerts, and
the alert has a sound, "PRINT DONE" and the progress alerts come as a plain
alert instead, so they sound like every other alert.

#### Chamber sensors

The script uses a Klipper `temperature_sensor`, `temperature_fan` or
`heater_generic` with "chamber", "enclosure" or "cavity" in its name. A BIQU
Panda Breath (`heater_generic panda_breath`, as the Snapmaker U1 Extended
Firmware and the pandabreath-klipper module name it) is found too. With a
chamber sensor and a heater, the sensor gives the temperature and the heater
its target: while the chamber heats up, the preparation screen shows
"CHAMBER 36/50C". The **Log** tab says what it found.

### Advanced

**Debug logging** (off) – writes `[KD]` lines about the ETA, tools and sounds
to the clock's **Log** tab. Useful when reporting a problem; turn it off
afterwards.

**Preview without printing** (off) – shows a pretend print, so you can see
the screens and test the alerts without the printer. While it's on, the
dashboard shows the preview instead of your printer, so turn it off when
you're done.

**Preview state** (printing) – which screen the preview shows: a print, one
of the preparation steps (preparing, heating the bed or nozzle, homing, bed
mesh, loading filament, priming), paused, filament out, complete, error,
milestone, layer, idle or offline. Press select to test that state's alert,
with the sound and sentence your settings give it:

| Preview state | Alert tested |
|---|---|
| complete | Print finished |
| error | Print failed, if that alert is on |
| paused, filament_out | The pause alert |
| milestone | The 50% progress alert |
| layer | Alert at layers: the first layer you entered, or the next layer of the pretend print |
| idle | Bed cooled down, if it's set |
| preparing | Chamber warm, if it's set |

### Options in the script

A few rarely changed values are in the **ADVANCED OPTIONS** block at the top
of `init()` in the script: custom alert sounds (a sound stored on the clock
or RTTTL text), the progress-bar glow, filament diameter and density for
gram estimates, how long the finish and LINK LOST screens stay, and whether
"Print finished" and the progress alerts use fireworks at all. Editing the
script stops Hub updates for it: see [Updates](#updates).

## Printer support

| Printer / feature | Status |
|---|---|
| Any Klipper + Moonraker printer | Supported |
| Multi-head: tool changers, IDEX, up to 16 heads | Supported |
| Snapmaker U1 (tested with the paxx12 Extended Firmware) | Supported, including its preparation steps, heat-soak countdown and loaded filaments |
| Gantry levelling (Voron QGL, Z-tilt) | Supported |
| Probes reporting each point (BLTouch, inductive, Klicky…), old and new Klipper output | Supported, with a live map of the mesh |
| KAMP adaptive mesh and line purge | Supported (tested on a Klipper Ender 3 with BLTouch) |
| Slicers without layer information | Supported (preparation is detected from Klipper itself) |
| AFC (Box Turtle and others), Happy Hare | Draft – feedback wanted |

## Troubleshooting

The script writes `[KD]` lines to the clock's **Log** tab when something is
wrong. Each line appears once, when the connection changes.

**"No answer from http://…"** – the clock cannot reach Moonraker. Check the
address and port, that the printer is on, and that it is on the same network
as the clock. Use the IP address: the clock cannot look up names such as
`mainsailos.local` (it then also logs "The clock cannot look up printer
names").

**"Moonraker refused access (HTTP 401)" or 403** – your Moonraker requires
a login for this clock. The best fix is to let Moonraker trust the clock: in `moonraker.conf`, add the clock's address – or your whole
network – to `trusted_clients`, then restart Moonraker:

```ini
[authorization]
trusted_clients:
    192.168.1.0/24
```

Most Moonraker installs (MainsailOS, KIAUH, stock Snapmaker U1 firmware)
already trust the local network, so this only matters if you turned on
forced logins.

If you cannot change `moonraker.conf`, enter Moonraker's
[API key](#moonraker-api-key) in the settings. If the log then says "Check the
Moonraker API key", the key is wrong.

**"Klipper shutdown: Lost communication with MCU"** (the idle screen shows
**SHUTDOWN / NO MCU**) – the computer running Moonraker is on, but the
printer's board is switched off or unplugged. Power the printer on; if
Klipper does not reconnect by itself, run `FIRMWARE_RESTART` from Mainsail
or Fluidd. While Klipper is down the clock shows no temperatures, because
Klipper's last readings stay frozen. A print that was running when Klipper
stopped counts as failed. Other "Klipper shutdown" or "Klipper error" lines
quote Klipper's own reason.

**"Moonraker answers, but the Klipper service is not running"** (screen:
**STOPPED**) – restart Klipper, for example from Mainsail's power menu.

**Preparation shows "PREPARING / Setting up" with an hourglass** – your printer does not report
what it is doing at that moment (no status messages, no probe output).
Heating, homing, levelling and probing are still detected on every printer.

**The finish time looks hours off** – set the clock's time zone in the
AWTRIX web UI.

## Help improve support for your printer

A **recording** of one print from your printer lets us replay it on a test
clock until the dashboard gets it right. Recordings of printers we have not
tested – especially AFC, Happy Hare and stock-firmware Snapmaker U1 – help a
lot. **[How to make and send a recording](docs/RECORDING.md)** – one download,
one command, and it only reads from your printer.

`tools/mock_moonraker.py` simulates printers for testing (`--help` lists the
profiles), and `tools/replay_moonraker.py` plays a recording back.
`tools/make_media.py` films the pictures on this page from the AWTRIX NG
emulator, and `tools/gif.py` records any AWTRIX display as an animated GIF.
[`tests/`](tests/README.md) runs the script on the AWTRIX NG emulator against
both, including recorded prints from a Snapmaker U1 and a Klipper Ender 3.

## Versions

What changed in each version: [CHANGELOG.md](CHANGELOG.md). Every version
is also a [GitHub release](https://github.com/isewise/Klipper-TC002-Script/releases)
with the script attached. How a release is made: [docs/RELEASING.md](docs/RELEASING.md).

## License

MIT – see [LICENSE](LICENSE). Use, change and share it freely; keep the
copyright notice.
