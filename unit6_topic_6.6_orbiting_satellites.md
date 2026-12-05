# Unit 6.6: Motion of Orbiting Satellites

<a id="6.6.A.1"></a>
## Conservation Laws in Orbit

For a small satellite of mass $m$ orbiting a massive central body $M$ ($M \gg m$):

$$U_g = -G\frac{Mm}{r}$$

*   **Circular Orbits ($r = \text{const}$):** Total mechanical energy $E$, gravitational potential energy $U_g$, kinetic energy $K$, and angular momentum $L$ are all **constant**.
*   **Elliptical Orbits ($r$ varies):** Total mechanical energy $E = K + U_g$ and angular momentum $L = rmv\sin\theta$ remain **constant** (since gravity points straight at the central body, exerting zero torque!). As the satellite moves closer ($r$ decreases), $U_g$ becomes more negative while $K$ and speed $v$ **increase**.

## Interactive Diagram: Conservation of $L$ and $E$ in an Elliptical Orbit

Compare **Perihelion** (closest point, small $r_1$, fast $v_1$) with **Aphelion** (farthest point, large $r_2$, slow $v_2$). Because $\vec{F}_g$ always points directly toward planet $M$, it exerts **zero torque**, so $L = r_1 m v_1 = r_2 m v_2$ stays constant:

```physics-diagram
{
  "version": 1,
  "width": 720,
  "height": 340,
  "showGrid": true,
  "elements": [
    {
      "id": "orbit-top",
      "type": "pen",
      "points": [[120, 175], [150, 95], [240, 58], [360, 48], [480, 58], [570, 95], [600, 175]],
      "color": "#7c3aed",
      "strokeWidth": 2.4
    },
    {
      "id": "orbit-bot",
      "type": "pen",
      "points": [[120, 175], [150, 255], [240, 292], [360, 302], [480, 292], [570, 255], [600, 175]],
      "color": "#7c3aed",
      "strokeWidth": 2.4
    },
    {
      "id": "planet-m",
      "type": "circle",
      "cx": 250,
      "cy": 175,
      "r": 32,
      "color": "#d97706",
      "label": "Planet M"
    },
    {
      "id": "sat-peri",
      "type": "circle",
      "cx": 120,
      "cy": 175,
      "r": 11,
      "color": "#dc2626"
    },
    {
      "id": "v-peri",
      "type": "vector",
      "x1": 120,
      "y1": 164,
      "x2": 120,
      "y2": 58,
      "color": "#dc2626"
    },
    {
      "id": "lbl-vp",
      "type": "label",
      "x": 18,
      "y": 95,
      "text": "v₁ (FAST!)",
      "color": "#dc2626"
    },
    {
      "id": "fg-peri",
      "type": "vector",
      "x1": 131,
      "y1": 175,
      "x2": 208,
      "y2": 175,
      "color": "#2563eb"
    },
    {
      "id": "lbl-fgp",
      "type": "label",
      "x": 140,
      "y": 158,
      "text": "F_g (τ=0)",
      "color": "#2563eb"
    },
    {
      "id": "lbl-peri",
      "type": "label",
      "x": 22,
      "y": 230,
      "text": "Perihelion (small r₁)",
      "color": "#dc2626"
    },
    {
      "id": "lbl-peri2",
      "type": "label",
      "x": 22,
      "y": 252,
      "text": "Max K, Min U_g",
      "color": "#64748b"
    },
    {
      "id": "sat-aph",
      "type": "circle",
      "cx": 600,
      "cy": 175,
      "r": 11,
      "color": "#0d9488"
    },
    {
      "id": "v-aph",
      "type": "vector",
      "x1": 600,
      "y1": 186,
      "x2": 600,
      "y2": 244,
      "color": "#0d9488",
      "label": "v₂ (slow)"
    },
    {
      "id": "fg-aph",
      "type": "vector",
      "x1": 589,
      "y1": 175,
      "x2": 515,
      "y2": 175,
      "color": "#2563eb"
    },
    {
      "id": "r2-line",
      "type": "line",
      "x1": 282,
      "y1": 175,
      "x2": 589,
      "y2": 175,
      "dashed": true,
      "color": "#64748b"
    },
    {
      "id": "lbl-r2",
      "type": "label",
      "x": 408,
      "y": 165,
      "text": "large r₂",
      "color": "#64748b"
    },
    {
      "id": "lbl-aph",
      "type": "label",
      "x": 455,
      "y": 38,
      "text": "Aphelion: Min K, Max U_g",
      "color": "#0d9488"
    },
    {
      "id": "foot-66",
      "type": "label",
      "x": 160,
      "y": 328,
      "text": "Both E = K + U_g and L = r₁mv₁ = r₂mv₂ stay constant!",
      "color": "#7c3aed"
    }
  ]
}
```

<a id="6.6.A.3"></a>
## Escape Velocity

**Escape velocity** ($v_{\text{esc}}$) is the minimum launch speed so the satellite reaches $r \to \infty$ with $v \to 0$ (meaning total mechanical energy $E = K + U_g = 0$):

$$\frac{1}{2}m v_{\text{esc}}^2 - G\frac{Mm}{r} = 0 \implies v_{\text{esc}} = \sqrt{\frac{2GM}{r}}$$
