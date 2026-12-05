# Unit 1: Newton's Third Law (Action & Reaction)

Whenever Object A exerts a force on Object B, Object B simultaneously exerts an equal and opposite force back on Object A:

$$\vec{F}_{12} = -\vec{F}_{21}$$

Two critical facts are easy to miss:
1. **The forces act on different objects.** That is why they never cancel each other out on a single free-body diagram.
2. **Equal force does not mean equal acceleration.** By Newton's Second Law ($a = F/m$), a lighter cart accelerates much faster than a heavier cart experiencing the exact same push!

## Interactive Lab: Pull-and-Release Action-Reaction Carts

In the simulation below, two carts rest on a frictionless track with a compressed spring bumper between them:
* **Pull either cart** outward or inward and release to trigger an interaction.
* Adjust **Mass 1 ($m_1$)** and **Mass 2 ($m_2$)** to see how unequal masses share the exact same impulse magnitude ($|J_1| = |J_2|$), while the lighter cart rockets away faster!
* Watch the telemetry bar verify **total momentum conservation**:

$$p_{\text{total}} = m_1 v_1 + m_2 v_2 \approx 0$$

```physics-sim
{
  "scenario": "action-reaction",
  "title": "Newton's 3rd Law: Pull & Release Carts",
  "allowScenarioSwitch": false,
  "mass1": 2,
  "mass2": 5,
  "showVectors": true
}
```

## Summary Points

* **Equal & Opposite Forces:** During contact, the red action vector $\vec{F}_{12}$ and blue reaction vector $\vec{F}_{21}$ always have identical lengths and opposite directions.
* **Momentum Conservation:** Because internal forces cancel across the two-cart system, total momentum before and after release stays constant.
* **Mass Ratio Rule:** If $m_2 = 2 m_1$, then after separation $|v_1| = 2 |v_2|$.
