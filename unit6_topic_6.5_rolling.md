# Unit 6.5: Rolling

<a id="6.5.A.1"></a>
## Rolling Without Slipping

When an object of radius $R$ rolls without slipping, its center-of-mass motion and rotation are locked together:

$$\Delta x_{\text{cm}} = R\Delta\theta, \qquad v_{\text{cm}} = R\omega, \qquad a_{\text{cm}} = R\alpha$$

Total kinetic energy is the sum of translational and rotational parts:

$$K_{\text{tot}} = K_{\text{trans}} + K_{\text{rot}} = \frac{1}{2}mv_{\text{cm}}^2 + \frac{1}{2}I_{\text{cm}}\omega^2$$

In ideal rolling without slipping, the contact point is instantaneously at rest relative to the surface, so **static friction dissipates zero mechanical energy**!

## Interactive Force Diagram: Rolling Without Slipping on an Incline

Look at where each force acts on the rolling disk: gravity $mg$ acts at the center ($\tau = 0$), normal force $F_N$ passes through the center ($\tau = 0$), and **static friction $f_s$ at the contact point** supplies the entire torque ($\tau = f_s R = I\alpha$) that makes the disk roll!

```physics-diagram
{
  "version": 1,
  "width": 720,
  "height": 340,
  "showGrid": true,
  "elements": [
    {
      "id": "ramp-65",
      "type": "incline",
      "x": 140,
      "y": 120,
      "base": 440,
      "height": 180,
      "color": "#64748b",
      "label": "θ"
    },
    {
      "id": "disk-65",
      "type": "circle",
      "cx": 360,
      "cy": 162,
      "r": 46,
      "color": "#7c3aed"
    },
    {
      "id": "mg-65",
      "type": "vector",
      "x1": 360,
      "y1": 162,
      "x2": 360,
      "y2": 295,
      "color": "#2563eb",
      "label": "mg (at CM, τ = 0)"
    },
    {
      "id": "fn-65",
      "type": "vector",
      "x1": 342,
      "y1": 205,
      "x2": 392,
      "y2": 82,
      "color": "#16a34a",
      "label": "F_N (through CM)"
    },
    {
      "id": "fs-65",
      "type": "vector",
      "x1": 342,
      "y1": 205,
      "x2": 248,
      "y2": 166,
      "color": "#dc2626"
    },
    {
      "id": "lbl-fs65",
      "type": "label",
      "x": 92,
      "y": 152,
      "text": "f_s (provides τ = f_s R!)",
      "color": "#dc2626"
    },
    {
      "id": "vcm-65",
      "type": "vector",
      "x1": 408,
      "y1": 162,
      "x2": 500,
      "y2": 200,
      "color": "#d97706",
      "label": "v_cm = Rω"
    },
    {
      "id": "contact-note",
      "type": "label",
      "x": 45,
      "y": 42,
      "text": "No-Slip Contact Point: v_contact = 0 ⇒ static friction dissipates 0 J!",
      "color": "#7c3aed"
    }
  ]
}
```

<a id="6.5.C.1"></a>
## Ramp Race: Ice Block vs. Solid Disk vs. Hoop

When released from the same height $h$ on an incline:
*   **Frictionless ice block:** all $mgh$ becomes $K_{\text{trans}}$, so it wins ($v = \sqrt{2gh}$).
*   **Solid disk ($I = \frac{1}{2}MR^2$):** shares $mgh$ between $K_{\text{trans}}$ and $K_{\text{rot}}$ ($a = \frac{2}{3}g\sin\theta$), finishing second.
*   **Hoop ($I = MR^2$):** puts half its energy into $K_{\text{rot}}$ ($a = \frac{1}{2}g\sin\theta$), finishing last.

![Ramp Race Comparison: Ice Block vs. Solid Disk vs. Hollow Hoop Energy Split](images/unit6_ramp_race.png)

>[!CALLOUT] Rolling While Slipping
> When slipping occurs, $v_{\text{cm}} \neq R\omega$, and kinetic friction at the sliding contact point **dissipates mechanical energy**.
