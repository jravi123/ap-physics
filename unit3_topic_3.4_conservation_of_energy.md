# Unit 3.4: Conservation of Energy

<a id="3.4.A.1"></a>
## Mechanical Energy and System Selection

**Mechanical energy** is the sum of a system's kinetic and potential energies: $E_{\text{mech}} = K + U$.

```mermaid
flowchart TD
    Q{"Are external work (W_ext) and nonconservative internal work (W_nc) zero?"} -->|"Yes"| C["Total Mechanical Energy is Constant: K_i + U_i = K_f + U_f"]
    Q -->|"No"| N["Energy changes by work done: K_i + U_i + W_ext = K_f + U_f + |Delta E_thermal|"]
    classDef cond fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef yes fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:1.8px
    classDef no fill:#ffe4e6,stroke:#e11d48,color:#881337,stroke-width:1.8px
    class Q cond
    class C yes
    class N no
```

>[!CALLOUT] Constant vs. Conserved (CED Appendix)
> Energy is **always conserved** in the universe. However, the mechanical energy *inside your chosen system* is **constant** only if no net external work transfers energy in or out and no nonconservative forces (like friction) dissipate energy into thermal energy or sound.

**Worked Example: Energy Bar Charts**
For a block-Earth system sliding down a frictionless ramp from height $h$:
*   Top: $K_i = 0$, $U_{g,i} = mgh$.
*   Bottom: $K_f = \frac{1}{2}mv^2 = mgh$, $U_{g,f} = 0$, giving $v = \sqrt{2gh}$ regardless of ramp angle!

![Energy Bar Charts: Frictionless Ramp Conservation vs. Rough Ramp Dissipation](images/unit3_energy_bar_charts.png)

## Interactive Lab: Frictionless vs. Rough Ramp Energy

Set **Friction ($\mu = 0$)** to observe mechanical energy conservation on a smooth incline, then increase $\mu$ and click **Release Block** to see how nonconservative friction reduces final kinetic energy:

```physics-sim
{
  "scenario": "incline",
  "title": "Unit 3.4 Lab: Ramp Energy Conservation & Friction",
  "allowScenarioSwitch": false,
  "gravity": 9.8,
  "mass1": 3,
  "inclineDeg": 30,
  "friction": 0,
  "showVectors": true
}
```
