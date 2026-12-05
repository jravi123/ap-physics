# Unit 2.9: Circular Motion

<a id="2.9.A.1"></a>
## Centripetal Acceleration and Net Force

An object moving in a circle of radius $r$ at speed $v$ experiences **centripetal acceleration** directed toward the center of the circle:

$$a_c = \frac{v^2}{r}$$

By Newton's Second Law, a net inward force ($F_c = m v^2 / r$) is required. **Centripetal force is not a new force**; it is supplied by real forces (tension, gravity, normal force, or static friction).

*   **Vertical loop minimum speed:** At the top of a vertical loop where $F_N \to 0$, gravity alone supplies $a_c$, giving $v_{\min} = \sqrt{gr}$.
*   **Period and frequency:** $T = \dfrac{1}{f} = \dfrac{2\pi r}{v}$.

## Interactive Diagram: Vertical Circular Loop & Centripetal Force

Inspect how real forces combine to supply inward centripetal acceleration $a_c = v^2/r$ at the top and bottom of a vertical loop. Notice at the top that **both** $F_g$ and $F_N$ point downward toward the center ($F_g + F_N = mv^2/r$), while at the bottom $F_N$ must exceed $F_g$ ($F_N - F_g = mv^2/r$)!

```physics-diagram
{
  "version": 1,
  "width": 720,
  "height": 360,
  "showGrid": true,
  "elements": [
    {
      "id": "loop-track",
      "type": "circle",
      "cx": 230,
      "cy": 180,
      "r": 120,
      "color": "#64748b"
    },
    {
      "id": "rad-line",
      "type": "line",
      "x1": 230,
      "y1": 180,
      "x2": 110,
      "y2": 180,
      "dashed": true,
      "color": "#64748b"
    },
    {
      "id": "rad-lbl",
      "type": "label",
      "x": 160,
      "y": 172,
      "text": "r",
      "color": "#64748b"
    },
    {
      "id": "top-car",
      "type": "circle",
      "cx": 230,
      "cy": 60,
      "r": 12,
      "color": "#7c3aed"
    },
    {
      "id": "top-v",
      "type": "vector",
      "x1": 242,
      "y1": 60,
      "x2": 330,
      "y2": 60,
      "color": "#0d9488",
      "label": "v (tangent)"
    },
    {
      "id": "top-fg",
      "type": "vector",
      "x1": 222,
      "y1": 72,
      "x2": 222,
      "y2": 135,
      "color": "#2563eb"
    },
    {
      "id": "top-fn",
      "type": "vector",
      "x1": 238,
      "y1": 72,
      "x2": 238,
      "y2": 115,
      "color": "#16a34a"
    },
    {
      "id": "top-lbl",
      "type": "label",
      "x": 248,
      "y": 110,
      "text": "F_g + F_N (inward)",
      "color": "#2563eb"
    },
    {
      "id": "bot-car",
      "type": "circle",
      "cx": 230,
      "cy": 300,
      "r": 12,
      "color": "#7c3aed"
    },
    {
      "id": "bot-v",
      "type": "vector",
      "x1": 218,
      "y1": 300,
      "x2": 120,
      "y2": 300,
      "color": "#0d9488"
    },
    {
      "id": "bot-v-lbl",
      "type": "label",
      "x": 100,
      "y": 325,
      "text": "v (tangent)",
      "color": "#0d9488"
    },
    {
      "id": "bot-fn",
      "type": "vector",
      "x1": 230,
      "y1": 288,
      "x2": 230,
      "y2": 195,
      "color": "#16a34a",
      "label": "F_N (large!)"
    },
    {
      "id": "bot-fg",
      "type": "vector",
      "x1": 230,
      "y1": 312,
      "x2": 230,
      "y2": 352,
      "color": "#2563eb",
      "label": "F_g"
    },
    {
      "id": "card-top",
      "type": "block",
      "x": 405,
      "y": 55,
      "w": 295,
      "h": 98,
      "color": "#2563eb",
      "label": "Top: F_g + F_N = mv²/r"
    },
    {
      "id": "top-min",
      "type": "label",
      "x": 428,
      "y": 138,
      "text": "Min speed (F_N=0): v = √(gr)",
      "color": "#dc2626"
    },
    {
      "id": "card-bot",
      "type": "block",
      "x": 405,
      "y": 210,
      "w": 295,
      "h": 98,
      "color": "#16a34a",
      "label": "Bottom: F_N - F_g = mv²/r"
    },
    {
      "id": "bot-note",
      "type": "label",
      "x": 438,
      "y": 292,
      "text": "Net inward: a_c = v²/r ↑",
      "color": "#16a34a"
    }
  ]
}
```

<a id="2.9.B.1"></a>
## Circular Orbits and Kepler's Third Law

For a satellite in circular orbit of radius $R$ around a central mass $M$, gravity provides the centripetal force ($G\frac{Mm}{R^2} = m\frac{4\pi^2 R}{T^2}$), yielding Kepler's Third Law:

$$T^2 = \frac{4\pi^2}{GM} R^3$$

>[!CALLOUT] Boundary Statement
> AP Physics 1 only requires quantitative analysis of banked curves with **no friction**, and does not require Kepler's first or second laws.
