# Unit 7.2: Frequency and Period of SHM

<a id="7.2.A.1"></a>
## Period of a Spring-Mass System vs. Simple Pendulum

Period $T$ (seconds per cycle) and frequency $f$ (cycles per second, Hz) are reciprocals:

$$T = \frac{1}{f}$$

1.  **Object on an ideal spring:**
    $$T_s = 2\pi \sqrt{\frac{m}{k}}$$
2.  **Simple pendulum (small angle):**
    $$T_p = 2\pi \sqrt{\frac{\ell}{g}}$$

>[!CALLOUT] What Does NOT Affect Period
> * Changing **amplitude $A$** does **not** change the period of an ideal spring or small-angle pendulum!
> * A spring's period $T_s$ is independent of gravity $g$ (same on the Moon as on Earth).
> * A pendulum's period $T_p$ is independent of bob mass $m$!

## Interactive Diagram: Spring-Mass vs. Simple Pendulum Period Factors

Compare what actually controls period $T$ for both canonical SHM oscillators — notice how **inertia** sits in the numerator and **restoring stiffness/gravity** sits in the denominator:

```physics-diagram
{
  "version": 1,
  "width": 720,
  "height": 330,
  "showGrid": true,
  "elements": [
    {
      "id": "div-72",
      "type": "line",
      "x1": 360,
      "y1": 20,
      "x2": 360,
      "y2": 310,
      "dashed": true,
      "color": "#64748b"
    },
    {
      "id": "t-sp72",
      "type": "label",
      "x": 42,
      "y": 38,
      "text": "Spring-Mass: T_s = 2π √(m / k)",
      "color": "#2563eb"
    },
    {
      "id": "ceil-s72",
      "type": "line",
      "x1": 110,
      "y1": 62,
      "x2": 240,
      "y2": 62,
      "dashed": false,
      "color": "#64748b"
    },
    {
      "id": "sp-72",
      "type": "spring",
      "x1": 175,
      "y1": 62,
      "x2": 175,
      "y2": 170,
      "coils": 7,
      "color": "#0d9488",
      "label": "k"
    },
    {
      "id": "blk-72",
      "type": "block",
      "x": 135,
      "y": 170,
      "w": 80,
      "h": 52,
      "color": "#2563eb",
      "label": "m"
    },
    {
      "id": "s72-1",
      "type": "label",
      "x": 24,
      "y": 258,
      "text": "✓ Depends on: mass m, stiffness k",
      "color": "#16a34a"
    },
    {
      "id": "s72-2",
      "type": "label",
      "x": 24,
      "y": 292,
      "text": "✗ No effect: gravity g, amplitude A",
      "color": "#dc2626"
    },
    {
      "id": "t-p72",
      "type": "label",
      "x": 395,
      "y": 38,
      "text": "Simple Pendulum: T_p = 2π √(ℓ / g)",
      "color": "#7c3aed"
    },
    {
      "id": "ceil-p72",
      "type": "line",
      "x1": 475,
      "y1": 62,
      "x2": 605,
      "y2": 62,
      "dashed": false,
      "color": "#64748b"
    },
    {
      "id": "vert-p72",
      "type": "line",
      "x1": 540,
      "y1": 62,
      "x2": 540,
      "y2": 218,
      "dashed": true,
      "color": "#64748b"
    },
    {
      "id": "str-p72",
      "type": "line",
      "x1": 540,
      "y1": 62,
      "x2": 605,
      "y2": 195,
      "dashed": false,
      "color": "#7c3aed"
    },
    {
      "id": "lbl-l72",
      "type": "label",
      "x": 582,
      "y": 130,
      "text": "length ℓ",
      "color": "#7c3aed"
    },
    {
      "id": "bob-72",
      "type": "circle",
      "cx": 605,
      "cy": 195,
      "r": 18,
      "color": "#d97706"
    },
    {
      "id": "g-vec72",
      "type": "vector",
      "x1": 465,
      "y1": 115,
      "x2": 465,
      "y2": 190,
      "color": "#2563eb",
      "label": "g"
    },
    {
      "id": "p72-1",
      "type": "label",
      "x": 382,
      "y": 258,
      "text": "✓ Depends on: length ℓ, gravity g",
      "color": "#16a34a"
    },
    {
      "id": "p72-2",
      "type": "label",
      "x": 382,
      "y": 292,
      "text": "✗ No effect: bob mass m, small A",
      "color": "#dc2626"
    }
  ]
}
```
