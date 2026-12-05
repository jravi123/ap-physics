# Unit 2.6: Gravitational Force

<a id="2.6.A.1"></a>
## Newton's Law of Universal Gravitation

Every two objects with mass exert an attractive gravitational force on each other along the line connecting their centers of mass:

$$|\vec{F}_g| = G\frac{m_1 m_2}{r^2}$$

where $G = 6.67 \times 10^{-11}\text{ N}\cdot\text{m}^2/\text{kg}^2$.

The **gravitational field strength** $g$ created by a planet of mass $M$ at distance $r$ is:

$$|\vec{g}| = \frac{|\vec{F}_g|}{m} = G\frac{M}{r^2}$$

Near Earth's surface ($r \approx R_E$), $g \approx 9.8\text{ N/kg}$ (or $9.8\text{ m/s}^2$), so weight is:

$$\text{Weight} = F_g = mg$$

![Inverse-Square Law of Universal Gravitation: g(r) = GM / r^2](images/unit2_gravity_inverse_square.png)

<a id="2.6.C.1"></a>
## Apparent Weight and Weightlessness

**Apparent weight** is the magnitude of the **normal force** $F_N$ exerted on a system.
*   In an elevator accelerating upward ($a > 0$), $F_N - mg = ma \implies F_N = m(g + a) > mg$.
*   In free fall ($a = g$ downward), $F_N = 0$: the object experiences **apparent weightlessness** even though gravity $mg$ still acts on it!

## Interactive Diagram: Universal Gravitation & Elevator Apparent Weight

Compare universal mutual attraction between two masses (left) with apparent weight inside an accelerating elevator vs. free fall (right). Try adjusting the green normal force arrow $F_N$ to simulate upward vs. downward acceleration!

```physics-diagram
{
  "version": 1,
  "width": 720,
  "height": 340,
  "showGrid": true,
  "elements": [
    {
      "id": "div-26",
      "type": "line",
      "x1": 355,
      "y1": 20,
      "x2": 355,
      "y2": 320,
      "dashed": true,
      "color": "#64748b"
    },
    {
      "id": "t-grav",
      "type": "label",
      "x": 30,
      "y": 38,
      "text": "Universal Gravitation (Equal & Opposite)",
      "color": "#2563eb"
    },
    {
      "id": "m1-26",
      "type": "circle",
      "cx": 95,
      "cy": 160,
      "r": 36,
      "color": "#2563eb",
      "label": "m₁"
    },
    {
      "id": "m2-26",
      "type": "circle",
      "cx": 290,
      "cy": 160,
      "r": 22,
      "color": "#0d9488",
      "label": "m₂"
    },
    {
      "id": "r-line",
      "type": "line",
      "x1": 95,
      "y1": 230,
      "x2": 290,
      "y2": 230,
      "dashed": true,
      "color": "#64748b"
    },
    {
      "id": "r-lbl",
      "type": "label",
      "x": 148,
      "y": 255,
      "text": "center distance r",
      "color": "#64748b"
    },
    {
      "id": "fg-12",
      "type": "vector",
      "x1": 131,
      "y1": 160,
      "x2": 188,
      "y2": 160,
      "color": "#dc2626"
    },
    {
      "id": "fg-21",
      "type": "vector",
      "x1": 268,
      "y1": 160,
      "x2": 211,
      "y2": 160,
      "color": "#dc2626"
    },
    {
      "id": "fg-lbl",
      "type": "label",
      "x": 118,
      "y": 115,
      "text": "F_g = G m₁m₂ / r²",
      "color": "#dc2626"
    },
    {
      "id": "t-elev",
      "type": "label",
      "x": 385,
      "y": 38,
      "text": "Apparent Weight (Scale F_N)",
      "color": "#16a34a"
    },
    {
      "id": "elev-up",
      "type": "block",
      "x": 395,
      "y": 150,
      "w": 84,
      "h": 54,
      "color": "#64748b",
      "label": "a ↑ > 0"
    },
    {
      "id": "fn-up",
      "type": "vector",
      "x1": 437,
      "y1": 150,
      "x2": 437,
      "y2": 58,
      "color": "#16a34a",
      "label": "F_N > mg"
    },
    {
      "id": "mg-up",
      "type": "vector",
      "x1": 437,
      "y1": 204,
      "x2": 437,
      "y2": 274,
      "color": "#2563eb",
      "label": "mg"
    },
    {
      "id": "elev-ff",
      "type": "block",
      "x": 575,
      "y": 150,
      "w": 92,
      "h": 54,
      "color": "#d97706",
      "label": "Free Fall"
    },
    {
      "id": "mg-ff",
      "type": "vector",
      "x1": 621,
      "y1": 204,
      "x2": 621,
      "y2": 274,
      "color": "#2563eb",
      "label": "mg only"
    },
    {
      "id": "ff-note",
      "type": "label",
      "x": 576,
      "y": 115,
      "text": "F_N = 0!",
      "color": "#dc2626"
    },
    {
      "id": "elev-foot",
      "type": "label",
      "x": 368,
      "y": 312,
      "text": "Up a: F_N = m(g+a) | Free fall: F_N = 0",
      "color": "#64748b"
    }
  ]
}
```

<a id="2.6.D.1"></a>
## Inertial vs. Gravitational Mass

*   **Inertial mass** measures resistance to acceleration ($m = F_{\text{net}}/a$).
*   **Gravitational mass** determines gravitational attraction ($F_g = mg$).
*   Experiments verify that inertial mass and gravitational mass are equivalent.
