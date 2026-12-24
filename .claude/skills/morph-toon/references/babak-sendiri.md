# Adding a scene type for one project

Create `<project>/babak_tambahan.py` with a `JENIS` dict. Each function takes the scene's JSON (`c`), its start and end in seconds (`a`, `e`) and returns `(svg, spec, sounds)`.

```python
import babak as B
import lukis as L

def piala(c, a, e):
    s = B.PLAIN + L.desk_far(1425)
    s += B.anim(L.T(540, 700, "#1", 260, L.GREEN, 900), "pop", a + 0.2, 540, 620)
    s += B.bust(540, 1000, 1.1)
    spec = B.spec("senyum", [[a + 0.3, a + 0.6, "suka"]], [a + 1.2], jenis="piala", cam=B.cam(1.0, 1.06))
    return s, spec, [(a + 0.2, "chime")]

JENIS = {"piala": piala}
```

An entry with the same name as a built-in type (`"meja"`, `"skrin"`, ...) replaces it for that project only; use this to adjust a drawing without touching the skill.

## Rules

- Canvas 1080×1920. Keep drawings between y 200 and y 1460: captions sit at y 1520.
- Reuse the character (`B.bust`, `L.hoodie`, `L.kepala`, `L.lengan`, `L.sarung`, `L.sarung_tunjuk`, `L.shoulders`) so it looks the same in every scene. Read `scripts/lukis.py` for props (room, desk, monitor, laptop, window, notes, cards) and `scripts/babak.py` for working examples.
- Motion comes only from `B.anim(svg, type, start, ox, oy, ...)` and the spec. No CSS animations, timers or random numbers: the renderer jumps to any frame and must get the same picture.

| `anim` type | Extra | Effect |
| --- | --- | --- |
| `pop` | | Scales in from the point with a little overshoot |
| `jatuh` | | Drops in |
| `lukis` | `d` | Draws a `<path pathLength="1">` |
| `apung` | `amp` | Bobs up and down |
| `putar` | `laju` (deg/s) | Spins about the point |
| `sapu` | `dari`, `ke`, `d` | Sweeps sideways back and forth |
| `masuk` | `dari="x y"`, `d` | Slides in from an offset |
| `turun` | | Falls from above |
| `sedut` | `ke="x y"` | Gets sucked to an offset and vanishes |
| `lebar` | `dari`, `ke`, `d` | Grows the width of the first rect inside |
| `taip` | `d` | Reveals left to right |
| `tekan` | | One button press |
| `tumbuh` | | Grows upward from the point |
| `goyang` | `fasa` | Glitch jitter, for broken screens only |

- `spec`: `B.spec(start_pose, [[from, to, pose]], [blink_times], tilt=[[t, deg]], dy=[[t, px]], jenis=..., cam=B.cam(z0, z1, ox, oy))`. Leave out `muka` (build the dict by hand: `{"jenis": ..., "cam": ...}`) when no face is visible.
- Hands: add `tangan={"jenis": ...}` to move them: `seret`, `taip2`, `taip_penat`, `cakap` (`t`), `bahu` (`t: [a, b]`), `tunjuk` (`t: [a, b]`), `hantar` (`t`). Each moves `lengan` and `sarung` pairs by their order in the SVG, so copy the order from the matching scene in `babak.py`.
- Sounds: `pop click whoosh notif bubble chime typing pencil clock glitch`.
