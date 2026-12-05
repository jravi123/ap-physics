# Unit 5.6: Newton's Second Law in Rotational Form

<a id="5.6.A.1"></a>
## Net Torque and Angular Acceleration

When net torque on a rigid system is nonzero, the system undergoes angular acceleration $\alpha_{\text{sys}}$ directly proportional to net torque and inversely proportional to rotational inertia:

$$\alpha_{\text{sys}} = \frac{\sum \tau}{I_{\text{sys}}} = \frac{\tau_{\text{net}}}{I_{\text{sys}}}$$

To solve problems involving falling masses attached to massive pulleys or unwinding yo-yos, perform **linear analysis** ($\sum F = ma$) and **rotational analysis** ($\sum \tau = I\alpha$) independently, then connect them using $a = r\alpha$.

**Worked Example: Falling Mass Spinning a Pulley**
A block of mass $m$ hangs from a string wrapped around a solid disk pulley ($M$, $R$, $I = \frac{1}{2}MR^2$).
1.  Block: $mg - T = ma$
2.  Pulley: $TR = I\alpha = (\frac{1}{2}MR^2)(a/R) \implies T = \frac{1}{2}Ma$
3.  Substitute $T$: $mg = (m + \frac{1}{2}M)a \implies a = \dfrac{mg}{m + \frac{1}{2}M}$

## Interactive Diagram: Coupled Pulley Rotation & Falling Mass

Notice how the string tension $T$ links the two analyses: on the massive pulley ($I = \frac{1}{2}MR^2$), $T$ pulls tangentially at radius $R$ to create clockwise torque $\tau = TR = I\alpha$; on the hanging block, $mg > T$ accelerates the mass downward at $a = R\alpha$:

```physics-diagram
{
  "version": 1,
  "width": 720,
  "height": 340,
  "showGrid": true,
  "elements": [
    {
      "id": "ceil-56",
      "type": "line",
      "x1": 115,
      "y1": 30,
      "x2": 315,
      "y2": 30,
      "dashed": false,
      "color": "#64748b"
    },
    {
      "id": "axle-mount",
      "type": "line",
      "x1": 215,
      "y1": 30,
      "x2": 215,
      "y2": 115,
      "dashed": false,
      "color": "#64748b"
    },
    {
      "id": "pulley-56",
      "type": "circle",
      "cx": 215,
      "cy": 115,
      "r": 58,
      "color": "#7c3aed"
    },
    {
      "id": "lbl-pul",
      "type": "label",
      "x": 45,
      "y": 100,
      "text": "Solid Disk",
      "color": "#7c3aed"
    },
    {
      "id": "lbl-i",
      "type": "label",
      "x": 45,
      "y": 122,
      "text": "I = ½ MR²",
      "color": "#7c3aed"
    },
    {
      "id": "r-56",
      "type": "line",
      "x1": 215,
      "y1": 115,
      "x2": 273,
      "y2": 115,
      "dashed": true,
      "color": "#64748b"
    },
    {
      "id": "lbl-r56",
      "type": "label",
      "x": 235,
      "y": 108,
      "text": "R",
      "color": "#64748b"
    },
    {
      "id": "string-56",
      "type": "line",
      "x1": 273,
      "y1": 115,
      "x2": 273,
      "y2": 230,
      "dashed": false,
      "color": "#d97706"
    },
    {
      "id": "t-pulley",
      "type": "vector",
      "x1": 273,
      "y1": 115,
      "x2": 273,
      "y2": 172,
      "color": "#d97706",
      "label": "T (τ = TR)"
    },
    {
      "id": "t-block",
      "type": "vector",
      "x1": 273,
      "y1": 230,
      "x2": 273,
      "y2": 182,
      "color": "#16a34a"
    },
    {
      "id": "lbl-tblock",
      "type": "label",
      "x": 168,
      "y": 212,
      "text": "T (on block)",
      "color": "#16a34a"
    },
    {
      "id": "blk-56",
      "type": "block",
      "x": 238,
      "y": 230,
      "w": 70,
      "h": 52,
      "color": "#2563eb",
      "label": "m"
    },
    {
      "id": "mg-56",
      "type": "vector",
      "x1": 273,
      "y1": 282,
      "x2": 273,
      "y2": 334,
      "color": "#dc2626",
      "label": "mg > T"
    },
    {
      "id": "eq-box56",
      "type": "block",
      "x": 455,
      "y": 60,
      "w": 240,
      "h": 210,
      "color": "#2563eb"
    },
    {
      "id": "e56-1",
      "type": "label",
      "x": 472,
      "y": 98,
      "text": "1. Block: mg - T = ma",
      "color": "#2563eb"
    },
    {
      "id": "e56-2",
      "type": "label",
      "x": 472,
      "y": 140,
      "text": "2. Pulley: TR = Iα",
      "color": "#7c3aed"
    },
    {
      "id": "e56-3",
      "type": "label",
      "x": 472,
      "y": 182,
      "text": "3. No-Slip Link: a = Rα",
      "color": "#d97706"
    },
    {
      "id": "e56-4",
      "type": "label",
      "x": 472,
      "y": 226,
      "text": "⇒ a = mg / (m + ½M)",
      "color": "#16a34a"
    }
  ]
}
```
