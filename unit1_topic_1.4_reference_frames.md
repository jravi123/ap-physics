# Unit 1.4: Reference Frames and Relative Motion

<a id="1.4.A.1"></a>
## Choosing a Reference Frame

A **reference frame** is the coordinate system and observer from which positions and velocities are measured. Different observers can report different velocities for the same object and both be completely correct.

<a id="1.4.B.1"></a>
## Relative Velocity in One Dimension

Suppose Observer A is on the ground and Observer B moves on a train at velocity $v_{B/A}$ relative to the ground. If a passenger walks inside the train at velocity $v_{P/B}$ relative to the train, the passenger's velocity relative to the ground is:

$$v_{P/A} = v_{P/B} + v_{B/A}$$

>[!CALLOUT] Inertial Reference Frames
> An **inertial reference frame** is one that is not accelerating (constant velocity). The acceleration of any object is identical as measured from all inertial reference frames!

**Worked Example: Walking on a Moving Walkway**
An airport walkway moves east at $+1.5\text{ m/s}$ relative to the terminal.
*   If you walk east at $+1.2\text{ m/s}$ on the walkway, a terminal observer sees $v = +1.5 + 1.2 = +2.7\text{ m/s}$ east.
*   If you walk west at $-1.2\text{ m/s}$ on the walkway, a terminal observer sees $v = +1.5 - 1.2 = +0.3\text{ m/s}$ east.

## Interactive Diagram: Adding Velocities Across Reference Frames

Compare the two walkway scenarios below. Select and resize either velocity vector to see how the passenger's velocity relative to the terminal ($v_{P/A} = v_{P/B} + v_{B/A}$) changes!

```physics-diagram
{
  "version": 1,
  "width": 720,
  "height": 320,
  "showGrid": true,
  "elements": [
    {
      "id": "lbl-c1",
      "type": "label",
      "x": 40,
      "y": 38,
      "text": "Case 1: Walking East (+1.2 m/s) on Eastbound Walkway (+1.5 m/s)",
      "color": "#16a34a"
    },
    {
      "id": "belt-1",
      "type": "block",
      "x": 60,
      "y": 55,
      "w": 600,
      "h": 34,
      "color": "#0d9488",
      "label": "Moving Walkway: v_B/A = +1.5 m/s (east)"
    },
    {
      "id": "v1-walkway",
      "type": "vector",
      "x1": 80,
      "y1": 115,
      "x2": 290,
      "y2": 115,
      "color": "#0d9488",
      "label": "+1.5 m/s"
    },
    {
      "id": "v1-person",
      "type": "vector",
      "x1": 290,
      "y1": 115,
      "x2": 460,
      "y2": 115,
      "color": "#2563eb",
      "label": "+1.2 m/s"
    },
    {
      "id": "v1-result",
      "type": "vector",
      "x1": 80,
      "y1": 152,
      "x2": 460,
      "y2": 152,
      "color": "#16a34a",
      "label": "v_P/A = +2.7 m/s (east)"
    },
    {
      "id": "sep",
      "type": "line",
      "x1": 40,
      "y1": 178,
      "x2": 680,
      "y2": 178,
      "dashed": true,
      "color": "#64748b"
    },
    {
      "id": "lbl-c2",
      "type": "label",
      "x": 40,
      "y": 205,
      "text": "Case 2: Walking West (-1.2 m/s) Against Eastbound Walkway (+1.5 m/s)",
      "color": "#7c3aed"
    },
    {
      "id": "v2-walkway",
      "type": "vector",
      "x1": 80,
      "y1": 240,
      "x2": 290,
      "y2": 240,
      "color": "#0d9488",
      "label": "+1.5 m/s"
    },
    {
      "id": "v2-person",
      "type": "vector",
      "x1": 290,
      "y1": 270,
      "x2": 122,
      "y2": 270,
      "color": "#dc2626",
      "label": "-1.2 m/s"
    },
    {
      "id": "v2-result",
      "type": "vector",
      "x1": 80,
      "y1": 302,
      "x2": 122,
      "y2": 302,
      "color": "#7c3aed"
    },
    {
      "id": "v2-res-lbl",
      "type": "label",
      "x": 136,
      "y": 306,
      "text": "v_P/A = +0.3 m/s (still east relative to terminal!)",
      "color": "#7c3aed"
    }
  ]
}
```

>[!CALLOUT] Boundary Statement
> Relative velocity calculations on the AP Physics 1 Exam are restricted to motion along one dimension.
