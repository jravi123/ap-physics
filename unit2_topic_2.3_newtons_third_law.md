# Unit 2.3: Newton's Third Law

<a id="2.3.A.1"></a>
## Action-Reaction Force Pairs

Newton's Third Law states that whenever Object A exerts a force on Object B, Object B simultaneously exerts an equal and opposite force on Object A:

$$\vec{F}_{\text{A on B}} = -\vec{F}_{\text{B on A}}$$

```mermaid
flowchart LR
    A["Object A (mass m1)"] <-->|"Equal Magnitude, Opposite Direction"| B["Object B (mass m2)"]
    classDef term fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e,stroke-width:2px
    class A,B term
```

>[!CALLOUT] Why Action-Reaction Pairs Never Cancel
> Action and reaction forces act on **two different objects**. To decide if a single object accelerates, you only add forces acting **on that object**.

<a id="2.3.A.3"></a>
## Ideal Strings, Tension, and Pulleys

*   **Tension ($T$)** is the macroscopic net force transmitted along a string or cable.
*   In an **ideal string** (negligible mass, does not stretch), tension is uniform everywhere in the string. In a massive hanging chain, tension is greater near the top because lower segments must be supported.
*   An **ideal pulley** has negligible mass and axle friction, so it redirects tension without changing its magnitude.

## Interactive Diagram: Separate FBDs & Ideal Pulley Tension

Look at why third-law force pairs never cancel on one object (left: separate FBDs for A and B) and how an ideal pulley redirects uniform tension $T$ (right). Click any vector to inspect or modify it!

```physics-diagram
{
  "version": 1,
  "width": 720,
  "height": 320,
  "showGrid": true,
  "elements": [
    {
      "id": "div-23",
      "type": "line",
      "x1": 400,
      "y1": 20,
      "x2": 400,
      "y2": 300,
      "dashed": true,
      "color": "#64748b"
    },
    {
      "id": "t-n3l",
      "type": "label",
      "x": 35,
      "y": 38,
      "text": "Third-Law Pair: Different Objects!",
      "color": "#2563eb"
    },
    {
      "id": "box-a",
      "type": "block",
      "x": 85,
      "y": 140,
      "w": 85,
      "h": 65,
      "color": "#2563eb",
      "label": "Block A"
    },
    {
      "id": "box-b",
      "type": "block",
      "x": 235,
      "y": 130,
      "w": 100,
      "h": 75,
      "color": "#0d9488",
      "label": "Block B"
    },
    {
      "id": "f-b-on-a",
      "type": "vector",
      "x1": 85,
      "y1": 172,
      "x2": 20,
      "y2": 172,
      "color": "#dc2626"
    },
    {
      "id": "lbl-fba",
      "type": "label",
      "x": 18,
      "y": 122,
      "text": "F_(B on A)",
      "color": "#dc2626"
    },
    {
      "id": "f-a-on-b",
      "type": "vector",
      "x1": 335,
      "y1": 172,
      "x2": 392,
      "y2": 172,
      "color": "#16a34a"
    },
    {
      "id": "lbl-fab",
      "type": "label",
      "x": 270,
      "y": 115,
      "text": "F_(A on B)",
      "color": "#16a34a"
    },
    {
      "id": "note-n3l",
      "type": "label",
      "x": 35,
      "y": 255,
      "text": "|F_(A on B)| = |F_(B on A)| (never cancel!)",
      "color": "#64748b"
    },
    {
      "id": "t-pulley",
      "type": "label",
      "x": 435,
      "y": 38,
      "text": "Ideal Pulley: Uniform T",
      "color": "#d97706"
    },
    {
      "id": "ceil-23",
      "type": "line",
      "x1": 490,
      "y1": 65,
      "x2": 640,
      "y2": 65,
      "dashed": false,
      "color": "#64748b"
    },
    {
      "id": "mount-23",
      "type": "line",
      "x1": 565,
      "y1": 65,
      "x2": 565,
      "y2": 110,
      "dashed": false,
      "color": "#64748b"
    },
    {
      "id": "pulley-23",
      "type": "circle",
      "cx": 565,
      "cy": 115,
      "r": 28,
      "color": "#64748b"
    },
    {
      "id": "rope-l",
      "type": "line",
      "x1": 537,
      "y1": 115,
      "x2": 537,
      "y2": 225,
      "dashed": false,
      "color": "#d97706"
    },
    {
      "id": "rope-r",
      "type": "line",
      "x1": 593,
      "y1": 115,
      "x2": 593,
      "y2": 200,
      "dashed": false,
      "color": "#d97706"
    },
    {
      "id": "m1-23",
      "type": "block",
      "x": 507,
      "y": 225,
      "w": 60,
      "h": 46,
      "color": "#2563eb",
      "label": "m₁"
    },
    {
      "id": "m2-23",
      "type": "block",
      "x": 563,
      "y": 200,
      "w": 60,
      "h": 54,
      "color": "#0d9488",
      "label": "m₂"
    },
    {
      "id": "t-up1",
      "type": "vector",
      "x1": 537,
      "y1": 225,
      "x2": 537,
      "y2": 165,
      "color": "#d97706"
    },
    {
      "id": "t-up2",
      "type": "vector",
      "x1": 593,
      "y1": 200,
      "x2": 593,
      "y2": 140,
      "color": "#d97706",
      "label": "T (same!)"
    },
    {
      "id": "t1-lbl",
      "type": "label",
      "x": 510,
      "y": 195,
      "text": "T",
      "color": "#d97706"
    }
  ]
}
```

## Interactive Lab: Equal Forces, Unequal Accelerations

Adjust $m_1$ and $m_2$ and click **Release Spring** to see identical force magnitudes produce larger acceleration on the lighter cart:

```physics-sim
{
  "scenario": "action-reaction",
  "title": "Unit 2.3 Lab: Newton's Third Law Carts",
  "allowScenarioSwitch": false,
  "mass1": 2,
  "mass2": 6,
  "showVectors": true
}
```
