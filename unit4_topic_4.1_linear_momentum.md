# Unit 4.1: Linear Momentum

<a id="4.1.A.1"></a>
## Momentum as a Vector

**Linear momentum** ($\vec{p}$) is the product of an object's mass and velocity:

$$\vec{p} = m\vec{v}$$

*   Momentum is a **vector** quantity pointing in the exact same direction as velocity $\vec{v}$ (units: $\text{kg}\cdot\text{m/s}$).
*   Unless otherwise stated, the term "momentum" in AP Physics 1 refers specifically to linear momentum.

<a id="4.1.A.3"></a>
## Collisions and Explosions

*   **Collision:** An interaction where internal forces between colliding objects are much larger than any external forces during the brief contact interval, so only initial and final states are analyzed.
*   **Explosion:** An interaction where internal forces (such as a compressed spring or chemical push) drive parts of a system apart.

## Interactive Diagram: Momentum Vector Scaling, Collisions & Explosions

Notice how a light fast object and a heavy slow object can carry identical momentum $\vec{p} = m\vec{v}$ (top), and compare colliding objects vs. an exploding spring-cart system (bottom):

```physics-diagram
{
  "version": 1,
  "width": 720,
  "height": 340,
  "showGrid": true,
  "elements": [
    {
      "id": "t-scale",
      "type": "label",
      "x": 35,
      "y": 36,
      "text": "Same Momentum p = +12 kg·m/s (Different m and v)",
      "color": "#2563eb"
    },
    {
      "id": "light-obj",
      "type": "circle",
      "cx": 85,
      "cy": 95,
      "r": 18,
      "color": "#2563eb",
      "label": "1 kg"
    },
    {
      "id": "v-fast",
      "type": "vector",
      "x1": 103,
      "y1": 95,
      "x2": 295,
      "y2": 95,
      "color": "#0d9488",
      "label": "v = 12 m/s → p = 12"
    },
    {
      "id": "heavy-obj",
      "type": "block",
      "x": 395,
      "y": 65,
      "w": 92,
      "h": 60,
      "color": "#7c3aed",
      "label": "4 kg"
    },
    {
      "id": "v-slow",
      "type": "vector",
      "x1": 487,
      "y1": 95,
      "x2": 555,
      "y2": 95,
      "color": "#0d9488",
      "label": "v = 3 m/s → p = 12"
    },
    {
      "id": "sep-41",
      "type": "line",
      "x1": 30,
      "y1": 158,
      "x2": 690,
      "y2": 158,
      "dashed": true,
      "color": "#64748b"
    },
    {
      "id": "div-41",
      "type": "line",
      "x1": 360,
      "y1": 158,
      "x2": 360,
      "y2": 325,
      "dashed": true,
      "color": "#64748b"
    },
    {
      "id": "t-coll",
      "type": "label",
      "x": 40,
      "y": 188,
      "text": "Collision (Brief Huge Internal Force)",
      "color": "#dc2626"
    },
    {
      "id": "c-a",
      "type": "block",
      "x": 55,
      "y": 230,
      "w": 64,
      "h": 48,
      "color": "#2563eb",
      "label": "A"
    },
    {
      "id": "c-pa",
      "type": "vector",
      "x1": 119,
      "y1": 254,
      "x2": 185,
      "y2": 254,
      "color": "#2563eb",
      "label": "p_A"
    },
    {
      "id": "c-b",
      "type": "block",
      "x": 255,
      "y": 230,
      "w": 64,
      "h": 48,
      "color": "#dc2626",
      "label": "B"
    },
    {
      "id": "c-pb",
      "type": "vector",
      "x1": 255,
      "y1": 254,
      "x2": 195,
      "y2": 254,
      "color": "#dc2626"
    },
    {
      "id": "c-pb-lbl",
      "type": "label",
      "x": 205,
      "y": 298,
      "text": "p_B",
      "color": "#dc2626"
    },
    {
      "id": "t-exp",
      "type": "label",
      "x": 388,
      "y": 188,
      "text": "Explosion (Driven Apart from Rest)",
      "color": "#d97706"
    },
    {
      "id": "e-a",
      "type": "block",
      "x": 450,
      "y": 230,
      "w": 58,
      "h": 48,
      "color": "#2563eb",
      "label": "m₁"
    },
    {
      "id": "e-sp",
      "type": "spring",
      "x1": 508,
      "y1": 254,
      "x2": 568,
      "y2": 254,
      "coils": 6,
      "color": "#d97706"
    },
    {
      "id": "e-b",
      "type": "block",
      "x": 568,
      "y": 230,
      "w": 58,
      "h": 48,
      "color": "#0d9488",
      "label": "m₂"
    },
    {
      "id": "e-p1",
      "type": "vector",
      "x1": 450,
      "y1": 254,
      "x2": 380,
      "y2": 254,
      "color": "#2563eb"
    },
    {
      "id": "e-p1-lbl",
      "type": "label",
      "x": 385,
      "y": 298,
      "text": "-p",
      "color": "#2563eb"
    },
    {
      "id": "e-p2",
      "type": "vector",
      "x1": 626,
      "y1": 254,
      "x2": 696,
      "y2": 254,
      "color": "#0d9488",
      "label": "+p"
    }
  ]
}
```
