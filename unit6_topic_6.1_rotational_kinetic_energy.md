# Unit 6.1: Rotational Kinetic Energy

<a id="6.1.A.1"></a>
## Kinetic Energy of Rotation

A rigid system rotating with angular velocity $\omega$ and rotational inertia $I$ has **rotational kinetic energy**:

$$K_{\text{rot}} = \frac{1}{2} I \omega^2$$

*   Rotational kinetic energy is a **scalar** quantity (in Joules).
*   A spinning wheel on a stationary axle has $v_{\text{cm}} = 0$, yet still possesses $K_{\text{rot}} = \frac{1}{2}I\omega^2 > 0$ because its constituent points are moving!
*   For a rigid body both translating and rotating, total kinetic energy is $K_{\text{tot}} = \frac{1}{2}Mv_{\text{cm}}^2 + \frac{1}{2}I_{\text{cm}}\omega^2$.

## Interactive Diagram: Pure Rotation vs. Rolling Kinetic Energy

Even when a wheel's center of mass is stationary ($v_{\text{cm}} = 0$, left), its spinning rim carries rotational kinetic energy $K_{\text{rot}} = \frac{1}{2}I\omega^2$. When rolling across the ground (right), total kinetic energy includes **both** translation and rotation:

```physics-diagram
{
  "version": 1,
  "width": 720,
  "height": 320,
  "showGrid": true,
  "elements": [
    {
      "id": "div-61",
      "type": "line",
      "x1": 350,
      "y1": 20,
      "x2": 350,
      "y2": 300,
      "dashed": true,
      "color": "#64748b"
    },
    {
      "id": "t-pure",
      "type": "label",
      "x": 55,
      "y": 38,
      "text": "Pure Rotation (Fixed Axle)",
      "color": "#7c3aed"
    },
    {
      "id": "w-pure",
      "type": "circle",
      "cx": 175,
      "cy": 165,
      "r": 78,
      "color": "#7c3aed"
    },
    {
      "id": "v-top-p",
      "type": "vector",
      "x1": 175,
      "y1": 87,
      "x2": 245,
      "y2": 87,
      "color": "#2563eb",
      "label": "v = Rω"
    },
    {
      "id": "v-bot-p",
      "type": "vector",
      "x1": 175,
      "y1": 243,
      "x2": 105,
      "y2": 243,
      "color": "#2563eb"
    },
    {
      "id": "lbl-p-cm",
      "type": "label",
      "x": 130,
      "y": 158,
      "text": "v_cm = 0",
      "color": "#64748b"
    },
    {
      "id": "lbl-p-k",
      "type": "label",
      "x": 65,
      "y": 290,
      "text": "K = K_rot = ½ I ω² > 0",
      "color": "#7c3aed"
    },
    {
      "id": "t-roll61",
      "type": "label",
      "x": 405,
      "y": 38,
      "text": "Translating + Rotating Wheel",
      "color": "#16a34a"
    },
    {
      "id": "ground-61",
      "type": "line",
      "x1": 380,
      "y1": 243,
      "x2": 690,
      "y2": 243,
      "dashed": false,
      "color": "#64748b"
    },
    {
      "id": "w-roll",
      "type": "circle",
      "cx": 520,
      "cy": 165,
      "r": 78,
      "color": "#16a34a"
    },
    {
      "id": "v-cm-r",
      "type": "vector",
      "x1": 520,
      "y1": 165,
      "x2": 620,
      "y2": 165,
      "color": "#16a34a",
      "label": "v_cm"
    },
    {
      "id": "v-top-r",
      "type": "vector",
      "x1": 520,
      "y1": 87,
      "x2": 660,
      "y2": 87,
      "color": "#2563eb",
      "label": "2 v_cm"
    },
    {
      "id": "lbl-r-k",
      "type": "label",
      "x": 382,
      "y": 290,
      "text": "K_tot = ½ M v_cm² + ½ I_cm ω²",
      "color": "#16a34a"
    }
  ]
}
```
