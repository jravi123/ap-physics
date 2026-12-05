# Unit 7.1: Defining Simple Harmonic Motion (SHM)

<a id="7.1.A.1"></a>
## Restoring Forces and Equilibrium

**Simple Harmonic Motion (SHM)** is periodic oscillation where the magnitude of the **restoring force** is directly proportional to displacement from the equilibrium position (and always points back toward equilibrium):

$$m a_x = -k \Delta x$$

*   At the **equilibrium position** ($x = 0$), the net force and acceleration are **zero**, while speed is **maximum**.
*   At the **turning points** ($x = \pm A$), displacement, restoring force, and acceleration have **maximum** magnitude, while velocity is **zero**.
*   A **simple pendulum** with a small angular displacement exhibits SHM because the restoring torque is proportional to the angle.

## Interactive Diagram: Restoring Force in a Spring Oscillator & Simple Pendulum

Inspect all three key positions of a horizontal spring oscillator (left: turning points $x = \pm A$ vs. equilibrium $x = 0$) and the restoring gravity component $mg\sin\theta$ on a small-angle pendulum (right):

```physics-diagram
{
  "version": 1,
  "width": 720,
  "height": 340,
  "showGrid": true,
  "elements": [
    {
      "id": "div-71",
      "type": "line",
      "x1": 455,
      "y1": 20,
      "x2": 455,
      "y2": 320,
      "dashed": true,
      "color": "#64748b"
    },
    {
      "id": "t-sp71",
      "type": "label",
      "x": 35,
      "y": 34,
      "text": "Spring SHM: F_s = -kx always points to x = 0",
      "color": "#2563eb"
    },
    {
      "id": "wall-71",
      "type": "line",
      "x1": 45,
      "y1": 55,
      "x2": 45,
      "y2": 310,
      "dashed": false,
      "color": "#64748b"
    },
    {
      "id": "eq-71",
      "type": "line",
      "x1": 245,
      "y1": 50,
      "x2": 245,
      "y2": 315,
      "dashed": true,
      "color": "#16a34a"
    },
    {
      "id": "lbl-eq71",
      "type": "label",
      "x": 226,
      "y": 332,
      "text": "x = 0",
      "color": "#16a34a"
    },
    {
      "id": "sp-comp",
      "type": "spring",
      "x1": 45,
      "y1": 85,
      "x2": 130,
      "y2": 85,
      "coils": 7,
      "color": "#dc2626"
    },
    {
      "id": "blk-comp",
      "type": "block",
      "x": 130,
      "y": 62,
      "w": 52,
      "h": 46,
      "color": "#dc2626",
      "label": "-A"
    },
    {
      "id": "f-comp",
      "type": "vector",
      "x1": 182,
      "y1": 85,
      "x2": 265,
      "y2": 85,
      "color": "#dc2626"
    },
    {
      "id": "lbl-fcomp",
      "type": "label",
      "x": 275,
      "y": 90,
      "text": "F_s max → (v=0)",
      "color": "#dc2626"
    },
    {
      "id": "sp-eq",
      "type": "spring",
      "x1": 45,
      "y1": 180,
      "x2": 219,
      "y2": 180,
      "coils": 7,
      "color": "#16a34a"
    },
    {
      "id": "blk-eq",
      "type": "block",
      "x": 219,
      "y": 157,
      "w": 52,
      "h": 46,
      "color": "#16a34a",
      "label": "0"
    },
    {
      "id": "v-eq",
      "type": "vector",
      "x1": 271,
      "y1": 180,
      "x2": 365,
      "y2": 180,
      "color": "#2563eb",
      "label": "v_max (F_s=0)"
    },
    {
      "id": "sp-str",
      "type": "spring",
      "x1": 45,
      "y1": 275,
      "x2": 310,
      "y2": 275,
      "coils": 7,
      "color": "#7c3aed"
    },
    {
      "id": "blk-str",
      "type": "block",
      "x": 310,
      "y": 252,
      "w": 52,
      "h": 46,
      "color": "#7c3aed",
      "label": "+A"
    },
    {
      "id": "f-str",
      "type": "vector",
      "x1": 310,
      "y1": 275,
      "x2": 225,
      "y2": 275,
      "color": "#dc2626"
    },
    {
      "id": "lbl-fstr",
      "type": "label",
      "x": 368,
      "y": 280,
      "text": "← F_s max",
      "color": "#dc2626"
    },
    {
      "id": "t-pend71",
      "type": "label",
      "x": 485,
      "y": 34,
      "text": "Simple Pendulum (small θ)",
      "color": "#0d9488"
    },
    {
      "id": "ceil-p71",
      "type": "line",
      "x1": 525,
      "y1": 55,
      "x2": 655,
      "y2": 55,
      "dashed": false,
      "color": "#64748b"
    },
    {
      "id": "vert-p71",
      "type": "line",
      "x1": 585,
      "y1": 55,
      "x2": 585,
      "y2": 265,
      "dashed": true,
      "color": "#64748b"
    },
    {
      "id": "string-p71",
      "type": "line",
      "x1": 585,
      "y1": 55,
      "x2": 655,
      "y2": 225,
      "dashed": false,
      "color": "#0d9488"
    },
    {
      "id": "bob-p71",
      "type": "circle",
      "cx": 655,
      "cy": 225,
      "r": 16,
      "color": "#0d9488"
    },
    {
      "id": "t-vec-p71",
      "type": "vector",
      "x1": 655,
      "y1": 225,
      "x2": 622,
      "y2": 148,
      "color": "#d97706",
      "label": "T"
    },
    {
      "id": "mg-p71",
      "type": "vector",
      "x1": 655,
      "y1": 225,
      "x2": 655,
      "y2": 318,
      "color": "#2563eb",
      "label": "mg"
    },
    {
      "id": "rest-p71",
      "type": "vector",
      "x1": 655,
      "y1": 225,
      "x2": 588,
      "y2": 254,
      "color": "#dc2626"
    },
    {
      "id": "lbl-rest71",
      "type": "label",
      "x": 476,
      "y": 292,
      "text": "Restoring: mg sinθ",
      "color": "#dc2626"
    },
    {
      "id": "lbl-th71",
      "type": "label",
      "x": 598,
      "y": 122,
      "text": "θ",
      "color": "#64748b"
    }
  ]
}
```
