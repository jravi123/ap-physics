# Unit 2.5: Newton's Second Law

<a id="2.5.A.1"></a>
## Unbalanced Forces and Acceleration

When external forces on a system do not sum to zero, the system's center of mass accelerates in the direction of the net external force:

$$\vec{a}_{\text{sys}} = \frac{\sum \vec{F}}{m_{\text{sys}}} = \frac{\vec{F}_{\text{net}}}{m_{\text{sys}}}$$

The velocity of a system's center of mass changes **if and only if** a nonzero net external force acts on the system.

<a id="2.5.A.3"></a>
## Applying Newton's Second Law in 2 Steps

```mermaid
flowchart TD
    S1["1. Draw Free-Body Diagram (only real forces)"] --> S2["2. Align axes (one axis along acceleration a)"]
    S2 --> S3["3. Write sum F_parallel = m a and sum F_perp = 0"]
    S3 --> S4["4. Solve symbolically before plugging in numbers"]
    classDef term fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e,stroke-width:2px
    classDef act fill:#f3e8ff,stroke:#7e22ce,color:#3b0764,stroke-width:1.8px
    class S1,S4 term
    class S2,S3 act
```

**Worked Example: Two-Block Atwood / Table System**
Block A ($m_A = 3.0\text{ kg}$) rests on a frictionless table and is tied by an ideal string over an ideal pulley to hanging Block B ($m_B = 2.0\text{ kg}$).
For the **two-block system**, the only unbalanced external force along the string's path is gravity on Block B ($m_B g$):

$$a_{\text{sys}} = \frac{m_B g}{m_A + m_B} = \frac{(2.0)(9.8)}{3.0 + 2.0} = 3.92\text{ m/s}^2$$

## Interactive Diagram: Two-Block Table & Pulley System

Explore the coupled system below! Notice that for the two-block system as a whole, the two tension arrows $T$ are **internal** and cancel out, leaving only $m_B g$ to accelerate the combined mass $(m_A + m_B)$. Try adding a friction vector on Block A to see how it would oppose motion!

```physics-diagram
{
  "version": 1,
  "width": 720,
  "height": 340,
  "showGrid": true,
  "elements": [
    {
      "id": "table-top",
      "type": "line",
      "x1": 60,
      "y1": 160,
      "x2": 480,
      "y2": 160,
      "dashed": false,
      "color": "#64748b"
    },
    {
      "id": "table-edge",
      "type": "line",
      "x1": 480,
      "y1": 160,
      "x2": 480,
      "y2": 325,
      "dashed": false,
      "color": "#64748b"
    },
    {
      "id": "pulley-25",
      "type": "circle",
      "cx": 495,
      "cy": 145,
      "r": 20,
      "color": "#64748b"
    },
    {
      "id": "blk-a",
      "type": "block",
      "x": 180,
      "y": 90,
      "w": 110,
      "h": 70,
      "color": "#2563eb",
      "label": "m_A = 3 kg"
    },
    {
      "id": "rope-h",
      "type": "line",
      "x1": 290,
      "y1": 125,
      "x2": 495,
      "y2": 125,
      "dashed": false,
      "color": "#d97706"
    },
    {
      "id": "rope-v",
      "type": "line",
      "x1": 515,
      "y1": 145,
      "x2": 515,
      "y2": 205,
      "dashed": false,
      "color": "#d97706"
    },
    {
      "id": "blk-b",
      "type": "block",
      "x": 467,
      "y": 205,
      "w": 96,
      "h": 60,
      "color": "#0d9488",
      "label": "m_B = 2 kg"
    },
    {
      "id": "fn-a",
      "type": "vector",
      "x1": 235,
      "y1": 90,
      "x2": 235,
      "y2": 30,
      "color": "#16a34a",
      "label": "F_N"
    },
    {
      "id": "fg-a",
      "type": "vector",
      "x1": 235,
      "y1": 160,
      "x2": 235,
      "y2": 225,
      "color": "#2563eb",
      "label": "m_A g"
    },
    {
      "id": "t-a",
      "type": "vector",
      "x1": 290,
      "y1": 125,
      "x2": 395,
      "y2": 125,
      "color": "#d97706",
      "label": "T (internal)"
    },
    {
      "id": "t-b",
      "type": "vector",
      "x1": 515,
      "y1": 205,
      "x2": 515,
      "y2": 150,
      "color": "#d97706"
    },
    {
      "id": "tb-lbl",
      "type": "label",
      "x": 528,
      "y": 182,
      "text": "T",
      "color": "#d97706"
    },
    {
      "id": "fg-b",
      "type": "vector",
      "x1": 515,
      "y1": 265,
      "x2": 515,
      "y2": 332,
      "color": "#dc2626",
      "label": "m_B g = 19.6 N"
    },
    {
      "id": "acc-sys",
      "type": "vector",
      "x1": 330,
      "y1": 52,
      "x2": 465,
      "y2": 52,
      "color": "#7c3aed",
      "label": "a_sys = 3.92 m/s²"
    },
    {
      "id": "note-25",
      "type": "label",
      "x": 75,
      "y": 285,
      "text": "Frictionless Table: Driving Force = m_B g",
      "color": "#64748b"
    }
  ]
}
```
