# Unit 8.4: Fluids and Conservation Laws

<a id="8.4.A.1"></a>
## Mass Conservation: The Continuity Equation

For an incompressible fluid flowing steadily through a completely filled pipe of varying cross-sectional area $A$, the volume flow rate ($V/t = Av$) is constant:

$$A_1 v_1 = A_2 v_2$$

Where a pipe narrows (smaller $A$, such as $R \to R/2$ making $A \to A/4$), the fluid speed **increases** ($v \to 4v$).

<a id="8.4.B.1"></a>
## Energy Conservation: Bernoulli's Equation & Torricelli's Theorem

Applying conservation of mechanical energy per unit volume along a streamline gives **Bernoulli's Equation**:

$$P_1 + \rho g y_1 + \frac{1}{2}\rho v_1^2 = P_2 + \rho g y_2 + \frac{1}{2}\rho v_2^2$$

For a fluid exiting a small hole a depth $\Delta y$ below the open top surface of a wide tank ($P_1 = P_2 = P_{\text{atm}}$ and $v_{\text{top}} \approx 0$), **Torricelli's Theorem** gives the exit speed:

$$v = \sqrt{2g\Delta y}$$

>[!CALLOUT] Linearizing Torricelli's Data (FRQ 3 Lab)
> To determine $g$ experimentally from exit speed $v$ vs. depth $h$, plot **$v^2$ on the vertical axis** vs. **$h$ on the horizontal axis**. Since $v^2 = (2g)h$, the slope of the best-fit line equals $2g$!

## Interactive Diagram: Continuity & Bernoulli Venturi Pipe + Torricelli Tank

Compare the narrowing Venturi pipe (top: smaller area $A_2 \implies$ faster speed $v_2 \implies$ lower pressure $P_2$) with a Torricelli open tank (bottom: exit speed depends only on vertical depth $\Delta y$ below the free surface):

```physics-diagram
{
  "version": 1,
  "width": 720,
  "height": 360,
  "showGrid": true,
  "elements": [
    {
      "id": "t-vent",
      "type": "label",
      "x": 35,
      "y": 30,
      "text": "Venturi Pipe: A₁v₁ = A₂v₂  &  Faster Flow ⇒ Lower Pressure",
      "color": "#2563eb"
    },
    {
      "id": "pipe-top",
      "type": "pen",
      "points": [[60, 50], [250, 50], [320, 74], [480, 74], [550, 50], [660, 50]],
      "color": "#64748b",
      "strokeWidth": 3
    },
    {
      "id": "pipe-bot",
      "type": "pen",
      "points": [[60, 146], [250, 146], [320, 122], [480, 122], [550, 146], [660, 146]],
      "color": "#64748b",
      "strokeWidth": 3
    },
    {
      "id": "v1-pipe",
      "type": "vector",
      "x1": 100,
      "y1": 98,
      "x2": 180,
      "y2": 98,
      "color": "#2563eb",
      "label": "v₁ (slow)"
    },
    {
      "id": "lbl-p1",
      "type": "label",
      "x": 95,
      "y": 135,
      "text": "Wide A₁, High P₁",
      "color": "#16a34a"
    },
    {
      "id": "v2-pipe",
      "type": "vector",
      "x1": 330,
      "y1": 98,
      "x2": 470,
      "y2": 98,
      "color": "#dc2626",
      "label": "v₂ (FAST!)"
    },
    {
      "id": "lbl-p2",
      "type": "label",
      "x": 325,
      "y": 162,
      "text": "Narrow A₂, Low P₂",
      "color": "#dc2626"
    },
    {
      "id": "sep-84",
      "type": "line",
      "x1": 30,
      "y1": 180,
      "x2": 690,
      "y2": 180,
      "dashed": true,
      "color": "#64748b"
    },
    {
      "id": "t-torr",
      "type": "label",
      "x": 35,
      "y": 206,
      "text": "Torricelli's Theorem: Open Tank Exit Speed v = √(2g Δy)",
      "color": "#0d9488"
    },
    {
      "id": "tank-84",
      "type": "block",
      "x": 90,
      "y": 225,
      "w": 190,
      "h": 115,
      "color": "#0d9488",
      "label": "Open Tank (P₀)"
    },
    {
      "id": "dy-84",
      "type": "vector",
      "x1": 65,
      "y1": 225,
      "x2": 65,
      "y2": 305,
      "color": "#7c3aed"
    },
    {
      "id": "lbl-dy84",
      "type": "label",
      "x": 22,
      "y": 270,
      "text": "Δy",
      "color": "#7c3aed"
    },
    {
      "id": "v-exit84",
      "type": "vector",
      "x1": 280,
      "y1": 305,
      "x2": 395,
      "y2": 305,
      "color": "#d97706",
      "label": "v = √(2g Δy)"
    },
    {
      "id": "jet-84",
      "type": "pen",
      "points": [[280, 305], [370, 310], [450, 326], [520, 350]],
      "color": "#2563eb",
      "strokeWidth": 3
    },
    {
      "id": "note-84",
      "type": "label",
      "x": 455,
      "y": 275,
      "text": "P₁ = P₂ = P_atm, v_top ≈ 0",
      "color": "#64748b"
    }
  ]
}
```

![Linearizing Torricelli's Theorem Data: Curved v vs h to Linear v^2 vs h](images/unit8_torricelli_linearization.png)
