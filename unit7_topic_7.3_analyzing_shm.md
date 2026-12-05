# Unit 7.3: Representing and Analyzing SHM

<a id="7.3.A.1"></a>
## Sinusoidal Position, Velocity, and Acceleration

Displacement from equilibrium in SHM can be modeled as a cosine or sine wave of amplitude $A$ and frequency $f$:

$$x(t) = A\cos(2\pi f t) \qquad \text{or} \qquad x(t) = A\sin(2\pi f t)$$

| Location | Position $x$ | Speed $|v|$ | Acceleration $|a|$ |
| :--- | :--- | :--- | :--- |
| Equilibrium ($x = 0$) | $0$ | Maximum ($v_{\max}$) | $0$ |
| Turning Points ($x = \pm A$) | $\pm A$ | $0$ | Maximum ($a_{\max} = kA/m$) |

![Synchronized Position, Velocity, and Acceleration Graphs for Simple Harmonic Motion](images/unit7_shm_kinematics_graphs.png)

## Interactive Lab: Pull & Release Harmonic Oscillator

Pull the mass away from $x = 0$ and release to watch the live sinusoidal wave trace and restoring force vector:

```physics-sim
{
  "scenario": "spring",
  "title": "Unit 7.3 Lab: Simple Harmonic Motion",
  "allowScenarioSwitch": false,
  "mass1": 2,
  "springK": 25,
  "damping": 0.01,
  "showVectors": true
}
```
