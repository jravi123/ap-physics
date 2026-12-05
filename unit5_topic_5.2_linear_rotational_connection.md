# Unit 5.2: Connecting Linear and Rotational Motion

<a id="5.2.A.1"></a>
## Linking Tangential and Angular Quantities

Every point on a rotating rigid system shares the **same angular velocity $\omega$ and angular acceleration $\alpha$**, while its linear (tangential) motion scales with distance $r$ from the rotation axis:

$$\Delta s = r \Delta\theta, \qquad v = r\omega, \qquad a_T = r\alpha$$

>[!CALLOUT] Tangential vs. Centripetal Acceleration
> A point on a spinning wheel whose angular speed is changing has **two** perpendicular acceleration components:
> * **Tangential acceleration** ($a_T = r\alpha$) changes the point's speed.
> * **Centripetal acceleration** ($a_c = v^2/r = r\omega^2$) changes the point's direction toward the center.

## Interactive Diagram: Linear vs. Rotational Scaling on a Spinning Wheel

Compare an inner point ($r = R/2$) and a rim point ($r = R$) on the same spinning wheel: both share identical $\omega$, yet the rim point moves twice as fast ($v = R\omega$) and experiences both tangential acceleration $a_T = R\alpha$ and inward centripetal acceleration $a_c = R\omega^2$:

```physics-diagram
{
  "version": 1,
  "width": 720,
  "height": 340,
  "showGrid": true,
  "elements": [
    {
      "id": "wheel-52",
      "type": "circle",
      "cx": 215,
      "cy": 175,
      "r": 122,
      "color": "#64748b"
    },
    {
      "id": "inner-ring",
      "type": "circle",
      "cx": 215,
      "cy": 175,
      "r": 60,
      "color": "#0d9488"
    },
    {
      "id": "spoke-r",
      "type": "line",
      "x1": 215,
      "y1": 175,
      "x2": 337,
      "y2": 175,
      "dashed": true,
      "color": "#64748b"
    },
    {
      "id": "pt-inner",
      "type": "circle",
      "cx": 275,
      "cy": 175,
      "r": 7,
      "color": "#0d9488"
    },
    {
      "id": "v-inner",
      "type": "vector",
      "x1": 275,
      "y1": 175,
      "x2": 275,
      "y2": 125,
      "color": "#0d9488"
    },
    {
      "id": "lbl-v1",
      "type": "label",
      "x": 182,
      "y": 152,
      "text": "v₁ = ½Rω",
      "color": "#0d9488"
    },
    {
      "id": "pt-rim52",
      "type": "circle",
      "cx": 337,
      "cy": 175,
      "r": 8,
      "color": "#2563eb"
    },
    {
      "id": "v-rim",
      "type": "vector",
      "x1": 337,
      "y1": 175,
      "x2": 337,
      "y2": 75,
      "color": "#2563eb",
      "label": "v₂ = Rω (2× faster!)"
    },
    {
      "id": "pt-top52",
      "type": "circle",
      "cx": 215,
      "cy": 53,
      "r": 8,
      "color": "#dc2626"
    },
    {
      "id": "at-vec",
      "type": "vector",
      "x1": 215,
      "y1": 53,
      "x2": 115,
      "y2": 53,
      "color": "#d97706"
    },
    {
      "id": "lbl-at",
      "type": "label",
      "x": 45,
      "y": 38,
      "text": "a_T = Rα (tangent)",
      "color": "#d97706"
    },
    {
      "id": "ac-vec",
      "type": "vector",
      "x1": 215,
      "y1": 53,
      "x2": 215,
      "y2": 120,
      "color": "#dc2626",
      "label": "a_c = Rω²"
    },
    {
      "id": "card-52",
      "type": "block",
      "x": 430,
      "y": 175,
      "w": 272,
      "h": 130,
      "color": "#7c3aed"
    },
    {
      "id": "n52-1",
      "type": "label",
      "x": 448,
      "y": 212,
      "text": "Same ω, Same α everywhere",
      "color": "#7c3aed"
    },
    {
      "id": "n52-2",
      "type": "label",
      "x": 448,
      "y": 248,
      "text": "Double r ⇒ Double v & a_T",
      "color": "#2563eb"
    },
    {
      "id": "n52-3",
      "type": "label",
      "x": 448,
      "y": 284,
      "text": "Total a = √(a_T² + a_c²)",
      "color": "#dc2626"
    }
  ]
}
```
