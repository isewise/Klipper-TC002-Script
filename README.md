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

Accuracy notes:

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
   from this repository on the **Scripts** tab of the AWTRIX web UI.
2. Open **Apps**, press the gear button on **Klipper Dashboard**, and enter
   your printer's **IP address**. The clock cannot look up names such as
   `voron.local`, so give the printer a fixed address in your router (a DHCP
   reservation). Port **7125** is Moonraker's own port; **80** also works
   when Mainsail or Fluidd serves your printer.
3. Start a print. The app joins the rotation when a print starts and leaves
   it afterwards (or stays, with **Show when idle**).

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
and pick a **Preview state**. Press select to test that state's alert. If you
turned them on, "bed cooled down" is on the **idle** state and "chamber warm"
on **preparing**.

## Settings

| Group | Settings |
|---|---|
| Connection | Printer IP address, port, printer label (for [more than one printer](#more-than-one-printer)), [Moonraker API key](#moonraker-api-key), refresh interval, idle refresh interval |
| Display | Look (minimal / standard / expressive – the default, with a drawing for each step), progress colour, seconds per page, material page, chamber temperature, show when idle, tool labels (T0… or H1…), filament units |
| Progress | Show preparation stages, ETA calculation |
| Alerts | Print finished, failed, paused or filament out, repeat pause alert, bed cooled down, repeat bed alert for, chamber warm, alert at layers, progress alerts, tool changes, printer lost mid-print, alert sounds, spoken alerts |
| Advanced | Debug logging, preview |

A few rarely changed values – custom alert sounds (a sound stored on the
clock or RTTTL text), glow, filament density, how long the finish and
"offline" screens stay – are in the **ADVANCED OPTIONS** block at the top
of `init()` in the script. Note: AWTRIX does not offer Hub updates for a
script you have edited.

**Bed cooled down** – after a print you were following ends, the clock shows
"BED COOL" once the bed is down to the temperature you set. 0 turns it off.
35 °C is a good start: on a Snapmaker U1, a 65 °C bed took about 30 minutes
to get there. The alert comes back every 3 minutes for as long as **Repeat
bed alert for** says, counted from the first alert (15 minutes; 0 alerts
once). It stops early when a new print starts, the
bed heats again or the printer is switched off. With alert sounds on **all**,
each one plays the sound, at night too. In the Expressive look the alert has
an animated icon: the bed turns from orange to blue, then a green check.

**Alert at layers** – enter one or more layers, such as `12, 40`, before or
during a print. "LAYER 12" appears as layer 12 starts. The list is for that
print only: it clears itself when the print ends, finished, failed or
cancelled. Layers already printed when you enter them never alert. With
alert sounds on **failures** or **all**, it plays the progress sound. The
clock cannot pause the printer: if you need the print to stop, add a pause
at that layer in your slicer – the clock then shows the pause alert too. On
a printer that does not report layers, the layer is worked out from the
nozzle height and can be off by one.

**Chamber** – the script uses a Klipper `temperature_sensor`,
`temperature_fan` or `heater_generic` with "chamber", "enclosure" or "cavity"
in its name. A BIQU Panda Breath (`heater_generic panda_breath`, as the
Snapmaker U1 Extended Firmware and the pandabreath-klipper module name it) is
found too. With a chamber sensor and a heater, the sensor gives the
temperature and the heater its target: while the chamber heats up, the
preparation screen shows "CHAMBER 36/50C". The **Log** tab says what it found. **Chamber warm** sets the
temperature for the "CHAMBER READY" alert. It appears once per warm-up, also
when you preheat before starting the print, but only after the clock saw the
chamber colder: a chamber still warm from the last print gives no alert. In
the Expressive look the alert has an animated icon: warm air rising in the
printer, then a green check. Pick a value your chamber reaches: a Snapmaker U1
printing PLA went from 21 °C to about 31 °C by the first layer and 43–47 °C
late in the print.

**Repeat pause alert** – needs **Print paused or filament out** to be on. The
reminders use the same sound as the pause alert, at night too.

**Spoken alerts** – the alerts that play a sound say what happened instead:
"Layer 25 is starting", "The bed has cooled down to 35 degrees". Progress
alerts add the time left once it is known: "The print is half done. About
1 hour 2 minutes left." A finished print says how long it took and the
filament it used: "Print finished in 2 hours 1 minute, using 7.6 meters of
filament", in grams when **Filament units** is set to grams. **Alert
sounds** still decides which alerts make a sound, so with it on **off**
nothing is spoken. With a printer label the sentence starts with it: "U1.
Print paused." The voice reads the label as it reads any word, so some
labels sound odd: "U1" comes out as "a 1". A clock without a voice plays
the melody, as before. The sentences are in English; a clock with a voice
pack for another language reads them with that voice.

**Sound volume** – alert sounds play at the **Alerts** volume of the clock's
mixer (**Audio** tab). The fireworks are drawn by the app, and the app's own
sounds play at the **Apps** volume. When Apps is set lower than Alerts, and
the alert has a sound, "PRINT DONE" and the progress alerts come as a plain
alert instead, so they sound like every other alert.

### Moonraker API key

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
