# Unit 4.4: Elastic and Inelastic Collisions

<a id="4.4.A.1"></a>
## Classifying Collisions

In any isolated collision ($\vec{F}_{\text{net,ext}} = 0$), **linear momentum is conserved**. Collisions are classified by what happens to **kinetic energy ($K$)**:

```mermaid
flowchart TD
    C["Isolated Collision (Momentum Conserved)"] --> E["Elastic: Total Kinetic Energy Conserved (Ki = Kf)"]
    C --> I["Inelastic: Total Kinetic Energy Decreases (Kf < Ki)"]
    I --> P["Perfectly Inelastic: Objects Stick Together (same vf)"]
    classDef term fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e,stroke-width:2px
    classDef yes fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:1.8px
    classDef no fill:#ffe4e6,stroke:#e11d48,color:#881337,stroke-width:1.8px
    class C term
    class E yes
    class I,P no
```

*   **Elastic Collision:** Total $K$ before equals total $K$ after ($K_i = K_f$). Individual objects can still gain or lose $K$.
*   **Inelastic Collision:** Some initial $K$ is transformed into thermal energy, sound, or deformation ($K_f < K_i$).
*   **Perfectly Inelastic Collision:** The colliding objects stick together and move with a single common velocity:

$$m_1 \vec{v}_{1i} + m_2 \vec{v}_{2i} = (m_1 + m_2)\vec{v}_f$$

**Worked Example: Perfectly Inelastic Collision**
Block 1 ($m_1 = 2.0\text{ kg}$, $v_{1i} = 6.0\text{ m/s}$) collides and sticks to stationary Block 2 ($m_2 = 4.0\text{ kg}$, $v_{2i} = 0$).

$$v_f = \frac{(2.0)(6.0) + 0}{2.0 + 4.0} = 2.0\text{ m/s}$$

Notice $K_i = \frac{1}{2}(2.0)(6.0)^2 = 36\text{ J}$, whereas $K_f = \frac{1}{2}(6.0)(2.0)^2 = 12\text{ J}$ ($24\text{ J}$ dissipated!).

## Interactive Diagram: Perfectly Inelastic Collision (Worked Example)

Compare **Before** (top) and **After** (bottom): total linear momentum stays constant at $12\text{ kg}\cdot\text{m/s}$, while sticking together dissipates $24\text{ J}$ of kinetic energy into heat and sound:

```physics-diagram
{
  "version": 1,
  "width": 720,
  "height": 320,
  "showGrid": true,
  "elements": [
    {
      "id": "t-b44",
      "type": "label",
      "x": 35,
      "y": 38,
      "text": "BEFORE: p_i = 12 kg·m/s   |   K_i = 36 J",
      "color": "#2563eb"
    },
    {
      "id": "track-b",
      "type": "line",
      "x1": 50,
      "y1": 135,
      "x2": 670,
      "y2": 135,
      "dashed": false,
      "color": "#64748b"
    },
    {
      "id": "m1-b",
      "type": "block",
      "x": 90,
      "y": 75,
      "w": 84,
      "h": 60,
      "color": "#2563eb",
      "label": "2.0 kg"
    },
    {
      "id": "v1-b",
      "type": "vector",
      "x1": 174,
      "y1": 105,
      "x2": 330,
      "y2": 105,
      "color": "#16a34a",
      "label": "v₁ᵢ = 6.0 m/s"
    },
    {
      "id": "m2-b",
      "type": "block",
      "x": 450,
      "y": 65,
      "w": 115,
      "h": 70,
      "color": "#0d9488",
      "label": "4.0 kg (v = 0)"
    },
    {
      "id": "sep-44",
      "type": "line",
      "x1": 30,
      "y1": 168,
      "x2": 690,
      "y2": 168,
      "dashed": true,
      "color": "#64748b"
    },
    {
      "id": "t-a44",
      "type": "label",
      "x": 35,
      "y": 200,
      "text": "AFTER (Stuck Together): p_f = 12 kg·m/s   |   K_f = 12 J  (ΔK = -24 J)",
      "color": "#dc2626"
    },
    {
      "id": "track-a",
      "type": "line",
      "x1": 50,
      "y1": 295,
      "x2": 670,
      "y2": 295,
      "dashed": false,
      "color": "#64748b"
    },
    {
      "id": "m12-a",
      "type": "block",
      "x": 260,
      "y": 225,
      "w": 170,
      "h": 70,
      "color": "#7c3aed",
      "label": "m₁ + m₂ = 6.0 kg"
    },
    {
      "id": "vf-a",
      "type": "vector",
      "x1": 430,
      "y1": 260,
      "x2": 530,
      "y2": 260,
      "color": "#d97706",
      "label": "v_f = 2.0 m/s"
    }
  ]
}
```
