# System response properties

In Chapter 4, we used transfer functions to calculate system responses and connected the poles to exponential decay and oscillation. We now examine the features of those responses that matter in engineering: how quickly the output settles, how much it overshoots, and what behavior remains in the long term. These features depend on the system's poles and zeros as well as the applied input. Unless stated otherwise, we will consider responses from zero initial state, with particular emphasis on the unit-step response.

For a stable system whose natural response decays, it is useful to separate the output into a **transient response**, which dies away over time, and a **steady-state response**, which describes the behavior that remains. For a step input, the steady-state response is a constant final value, while the transient describes how the output approaches it. We begin by studying these two parts for second-order systems, then introduce a more precise description of stability.

## Transient response

The **transient response** is the part of the output that dies away as the system approaches its steady-state behavior. For a step input, it determines how quickly the output reaches its final value, whether it overshoots, and how much it oscillates along the way. We can measure these features from a computed response, but standard second-order models also give useful formulas that connect them directly to the poles.

### Step response of a second-order system

Recall the standard second-order transfer function from {eq}`eq-ch4-2nd-order-system`:

```{math}
G(s)=K\frac{\omega_n^2}{s^2+2\zeta\omega_n s+\omega_n^2}.
```

For the formulas below, assume $K>0$, $\omega_n>0$, and an **underdamped** system with $0<\zeta<1$. Define the exponential decay rate and damped natural frequency as

```{math}
\sigma=\zeta\omega_n,
\qquad
\omega_d=\omega_n\sqrt{1-\zeta^2}.
```

The poles are $-\sigma\pm i\omega_d$. Completing the square gives

```{math}
G(s)=K\frac{\omega_n^2}{(s+\sigma)^2+\omega_d^2}.
```

For a unit step input and zero initial state, $U(s)=1/s$. Partial fractions give

```{math}
\begin{aligned}
X(s)&=\frac{K\omega_n^2}{s\bigl((s+\sigma)^2+\omega_d^2\bigr)}\\
&=K\left[\frac{1}{s}
-\frac{s+\sigma}{(s+\sigma)^2+\omega_d^2}
-\frac{\sigma}{(s+\sigma)^2+\omega_d^2}\right].
\end{aligned}
```

Taking the inverse Laplace transform yields

```{math}
:label: eq-5-step-response-time
x(t)=K\left[1-e^{-\sigma t}
\left(\cos(\omega_d t)+\frac{\sigma}{\omega_d}\sin(\omega_d t)\right)\right],
\qquad t\geq 0.
```

The constant term $K$ is the steady-state value. The remaining terms form the transient response: an oscillation whose amplitude decays exponentially. A larger $\sigma$ produces faster decay, while $\omega_d$ determines the oscillation frequency.

{numref}`fig-ch5-second-order-step-responses` compares several damping ratios. The critically damped curve, $\zeta=1$, is included for comparison; its step response is $x(t)=K[1-(1+\omega_n t)e^{-\omega_n t}]$, rather than the underdamped expression above.

```{figure} figs/second-order-step-responses.svg
:name: fig-ch5-second-order-step-responses
:alt: Normalized second-order unit-step responses for damping ratios 0.2, 0.5, 0.7, and 1. The underdamped responses overshoot and oscillate with diminishing amplitude, while the critically damped response rises monotonically. A shaded band marks values within 2 percent of the final value.
:width: 100%
:align: center

Second-order step responses from zero initial state, plotted against normalized time $\omega_n t$. Each curve approaches $x(t)/K=1$. The shaded region is the $2\%$ settling band; a response has settled only after it enters this band and stays there.
```

### Measures of transient behavior

The following measures describe the step response of this standard model. The peak-time and overshoot formulas are exact for $0<\zeta<1$; the settling-time and rise-time estimates are approximations.

**Settling time, $t_s$.** This is the time after which the response remains within a specified tolerance of its final value. For a tolerance $\epsilon$, the requirement is

```{math}
\lvert x(t)-K\rvert\leq\epsilon K
\qquad\text{for all }t\geq t_s.
```

Common choices are $\epsilon=0.02$ and $0.01$. Using the dominant decay factor $e^{-\sigma t}$ gives the familiar estimates

```{math}
\begin{aligned}
t_s&\approx\frac{-\ln\epsilon}{\sigma},\\
t_s&\approx\frac{4}{\zeta\omega_n} &&\text{for a }2\%\text{ band},\\
t_s&\approx\frac{4.6}{\zeta\omega_n} &&\text{for a }1\%\text{ band}.
\end{aligned}
```

These estimates do not locate the exact last crossing of the tolerance band. A conservative bound follows from $\lvert x(t)-K\rvert/K\leq e^{-\sigma t}/\sqrt{1-\zeta^2}$: once $t\geq\ln\!\bigl(1/(\epsilon\sqrt{1-\zeta^2})\bigr)/\sigma$, the response is guaranteed to remain within the band.

**Rise time, $t_r$.** We use the **10–90% convention**: $t_r=t_{90}-t_{10}$, where $t_{10}$ and $t_{90}$ are the first times the response reaches $0.1K$ and $0.9K$. These crossing times can be found numerically from {eq}`eq-5-step-response-time`. A rough rule of thumb for moderate damping is $t_r\approx 1.8/\omega_n$, but the actual value also depends on $\zeta$.

**Peak time, $t_p$.** This is the time of the first maximum. Differentiating {eq}`eq-5-step-response-time` and finding the first positive stationary point gives

```{math}
t_p=\frac{\pi}{\omega_d}
=\frac{\pi}{\omega_n\sqrt{1-\zeta^2}}.
```

**Maximum overshoot, $M_p$.** This is the amount by which the first peak exceeds the final value, normalized by that final value:

```{math}
M_p=\frac{x(t_p)-K}{K}
=\exp\left(-\frac{\pi\zeta}{\sqrt{1-\zeta^2}}\right).
```

For example, $M_p=0.3$ means that the peak is $30\%$ above the final value, so $x(t_p)=1.3K$. For the standard model, overshoot depends only on $\zeta$, while peak time also depends on $\omega_n$.

### Pole locations and transient specifications

The transient measures above have a geometric interpretation in the complex **$s$-plane**. For an underdamped pole pair $p,\bar p=-\sigma\pm i\omega_d$, the distance left of the imaginary axis is $\sigma$, the distance above or below the real axis is $\omega_d$, and the distance from the origin is $\omega_n$:

```{math}
\sigma=-\operatorname{Re}(p),
\qquad
\omega_d=\lvert\operatorname{Im}(p)\rvert,
\qquad
\omega_n=\lvert p\rvert=\sqrt{\sigma^2+\omega_d^2}.
```

If $\theta$ is measured from the negative real axis to the upper pole, then $\zeta=\cos\theta=\sigma/\omega_n$. These relationships are illustrated in {numref}`fig-ch5-transient-pole-regions`.

```{figure} figs/transient-pole-regions.svg
:name: fig-ch5-transient-pole-regions
:alt: The left panel locates a conjugate pole pair at minus sigma plus or minus i omega d, showing sigma as the horizontal distance from the imaginary axis, omega d as the vertical distance from the real axis, and omega n as the radial distance from the origin. The right panel shows a vertical settling-time boundary, damping-ratio rays for an overshoot constraint, a natural-frequency circle for an approximate rise-time constraint, and horizontal peak-time boundaries. The shaded region satisfies all four illustrated constraints.
:width: 100%
:align: center

Pole geometry and illustrative transient-response constraints for the standard underdamped second-order model. Time is measured in seconds. On the right, the shaded region combines $\sigma\geq2$, $\zeta\geq0.591$, $\omega_n\geq3$, and $\omega_d\geq2$. Settling- and rise-time boundaries use approximations; overshoot and peak-time boundaries use the exact formulas. The marked pair $p=-3\pm2.5i$ lies in the intersection.
```

| Transient requirement | Corresponding region in the left half-plane |
| :--- | :--- |
| Shorter settling time | Farther left: using the $2\%$ estimate, $t_s\lesssim T_s$ suggests $\sigma\gtrsim4/T_s$, or $\operatorname{Re}(p)\lesssim-4/T_s$. |
| Smaller overshoot | Within a wedge about the negative real axis: $M_p\leq M_{\max}$ requires $\zeta\geq\zeta_{\min}$, so $\theta\leq\cos^{-1}(\zeta_{\min})$. |
| Shorter rise time | Outside a circle centered at the origin: the rough estimate $t_r\approx1.8/\omega_n$ suggests $\omega_n\gtrsim1.8/T_r$ for a target $T_r$. |
| Earlier first peak | Farther from the real axis: $t_p\leq T_p$ requires $\omega_d\geq\pi/T_p$, giving two regions above and below a horizontal band. |

For a specified fractional overshoot $0<M_{\max}<1$, the damping-ratio boundary is

```{math}
\zeta_{\min}=\frac{-\ln M_{\max}}
{\sqrt{\pi^2+(\ln M_{\max})^2}}.
```

For example, $M_{\max}=0.1$ gives $\zeta_{\min}\approx0.591$. The right panel combines this $10\%$ overshoot limit with targets of $2$ seconds for settling, $0.6$ seconds for rise time, and $\pi/2$ seconds for peak time. The shaded intersection is a guide to candidate pole locations; the actual settling and rise times should be checked from the response because their boundary formulas are approximate.

These regions make the tradeoffs visible. Moving a pole changes several quantities at once, so meeting one target does not automatically satisfy the others. Choosing poles in their common region helps translate response requirements into constraints on physical parameters or controller design. The geometric interpretation applies to the standard second-order model used here; additional poles or zeros can change the response.

:::{admonition} Example: Choosing poles to meet transient requirements
:class: example
:name: ch5-transient-pole-design

Choose a unit-static-gain second-order model whose unit-step response, from zero initial state, meets the following targets:

- $2\%$ settling time: $t_s\leq2$ s.
- 10–90% rise time: $t_r\leq0.6$ s.
- Maximum overshoot: $M_p\leq0.1$, or $10\%$.
- First peak time: $t_p\leq\pi/2$ s.

**Translate the targets into pole regions.** Using the formulas above gives

```{math}
\begin{aligned}
\sigma&\gtrsim\frac{4}{2}=2 &&\text{(settling-time estimate)},\\
\omega_n&\gtrsim\frac{1.8}{0.6}=3 &&\text{(rise-time estimate)},\\
\zeta&\geq\frac{-\ln(0.1)}{\sqrt{\pi^2+\ln^2(0.1)}}\approx0.591
&&\text{(overshoot)},\\
\omega_d&\geq\frac{\pi}{\pi/2}=2 &&\text{(peak time)}.
\end{aligned}
```

These are the four regions shown in the right panel of {numref}`fig-ch5-transient-pole-regions`.

**Select a candidate pair.** Try the marked poles $p=-3\pm2.5i$. Their geometry gives

```{math}
\sigma=3,\qquad \omega_d=2.5,\qquad
\omega_n=\sqrt{3^2+2.5^2}\approx3.905,\qquad
\zeta=\frac{3}{\sqrt{3^2+2.5^2}}\approx0.768.
```

The pair lies in the shaded intersection. Taking $K=1$ gives the model

```{math}
G(s)=\frac{15.25}{s^2+6s+15.25}.
```

**Check the actual response.** Its step response is

```{math}
x(t)=1-e^{-3t}\bigl(\cos(2.5t)+1.2\sin(2.5t)\bigr).
```

The formulas give $M_p=e^{-3\pi/2.5}\approx0.0231$ and $t_p=\pi/2.5\approx1.257$ s. Evaluating the threshold crossings numerically gives $t_{10}\approx0.131$ s, $t_{90}\approx0.733$ s, and the following results:

| Measure | Target | Candidate response |
| :--- | :--- | :--- |
| $2\%$ settling time | $\leq2$ s | $t_s\approx1.411$ s: meets target |
| 10–90% rise time | $\leq0.6$ s | $t_r\approx0.602$ s: slightly exceeds target |
| Maximum overshoot | $\leq10\%$ | $M_p\approx2.31\%$: meets target |
| Peak time | $\leq\pi/2\approx1.571$ s | $t_p\approx1.257$ s: meets target |

The rough rise-time estimate predicted $t_r\approx1.8/3.905\approx0.461$ s. The actual rise time is longer, illustrating why a candidate in the plotted region still needs to be checked.

**Refine the poles.** Move both poles $10\%$ farther from the origin along the same rays, to $p=-3.3\pm2.75i$. This increases $\sigma$, $\omega_d$, and $\omega_n$ by a factor of $1.1$ while keeping $\zeta$ unchanged. For this standard model, the response is compressed in time by the same factor, so its timing measures are divided by $1.1$ and its overshoot is unchanged:

```{math}
\begin{aligned}
t_s&\approx1.283\text{ s}, & t_r&\approx0.547\text{ s},\\
t_p&\approx1.142\text{ s}, & M_p&\approx2.31\%.
\end{aligned}
```

The revised model meets all four targets. This example shows how pole geometry supplies a useful starting point, while checking the response confirms whether the design meets the requirements.
:::

```{exercise} Impulse response
:label: impulse response derivation

For the standard second-order system with $0<\zeta<1$, find the impulse response from zero initial state. Use $u(t)=\delta(t)$, so $U(s)=1$, and express your answer in terms of $K$, $\omega_n$, $\sigma$, and $\omega_d$.
```

## Steady-state response

The **steady-state response** describes the output's long-term behavior after the transient terms have died away. For a stable system driven by a constant input, this is a constant **final value**. Other inputs can produce different long-term behavior: a sinusoidal input, for example, can produce a sinusoidal steady-state response. Here, we focus on responses that settle to a finite constant.

We can often find that constant directly from $X(s)$, without computing the full inverse Laplace transform.

:::{admonition} Theorem (Final-value theorem)
:class: definition

For a rational output transform $X(s)$, if every pole of $sX(s)$ lies strictly in the open left half-plane after cancellations, then

```{math}
:label: eq-ch5-final-value
x_{\mathrm{ss}}=\lim_{t\to\infty}x(t)
=\lim_{s\to 0}sX(s).
```

The pole condition ensures that the nonconstant terms decay, so a finite final value exists.
:::

The condition concerns the **output transform** $X(s)$, which depends on both the system and its input. A stable system alone does not guarantee a constant final value for every input. Likewise, a finite result from evaluating $sX(s)$ at $s=0$ does not by itself establish that the response settles.

:::{admonition} Example: Final value of a second-order step response
:class: example
:name: ch5-second-order-final-value

Consider the standard second-order model

```{math}
G(s)=K\frac{\omega_n^2}{s^2+2\zeta\omega_n s+\omega_n^2},
```

with $\omega_n>0$ and $\zeta>0$, driven by a unit step from zero initial state. Since $U(s)=1/s$,

```{math}
X(s)=G(s)U(s)=\frac{G(s)}{s},
\qquad sX(s)=G(s).
```

The poles of $G(s)$ lie in the open left half-plane, so the final-value theorem applies:

```{math}
\begin{aligned}
x_{\mathrm{ss}}
&=\lim_{s\to 0}G(s)\\
&=\lim_{s\to 0}K\frac{\omega_n^2}{s^2+2\zeta\omega_n s+\omega_n^2}\\
&=K.
\end{aligned}
```

Thus, the unit-step response approaches the **static gain** $G(0)=K$. More generally, a step of amplitude $A$ gives $x_{\mathrm{ss}}=AK$. The parameters $\zeta$ and $\omega_n$ determine how the output approaches this value, while $K$ sets the final scale.
:::

The assumption $\zeta>0$ matters. For an undamped system, $\zeta=0$, the poles lie on the imaginary axis and the step response retains oscillations. Although $G(0)=K$ is still finite, it is not a final value that the response approaches.

## Stability

Stability describes how a system behaves under excitation and is essential when assessing whether a model is suitable for an engineering application. There are several notions of stability, depending on whether we are studying internal state motion, sensitivity to initial conditions, or the relationship between inputs and outputs. Here, we focus on **bounded-input, bounded-output (BIBO) stability**.

The central question is whether a bounded input can produce an unbounded output. A BIBO-stable system need not settle to a constant: a bounded sinusoidal input can produce a bounded sinusoidal response. What matters is that the output remains bounded whenever the input is bounded.

:::{admonition} Definition (BIBO stability)
:class: definition

A system is **bounded-input, bounded-output stable** if, starting from zero initial state, every bounded input produces a bounded output. Specifically, whenever a finite constant $C$ exists such that

```{math}
\lvert u(t)\rvert\leq C\qquad\text{for all }t\geq 0,
```

there is a finite constant $B$ such that

```{math}
\lvert x(t)\rvert\leq B\qquad\text{for all }t\geq 0.
```

The output bound may depend on the system and the input, but it must not grow with time.
:::

The word **every** is important. Showing that one input gives a bounded response does not establish BIBO stability. To show that a system is not BIBO stable, however, it is enough to find one bounded input that produces an unbounded output.

### Checking stability from the poles

For the causal, finite-dimensional models studied here, we can test BIBO stability directly from a proper rational transfer function.

:::{admonition} Theorem (Pole test for BIBO stability)
:class: definition

A causal LTI system with a **proper rational transfer function** $G(s)=N(s)/D(s)$ is BIBO stable **if and only if** every pole lies strictly in the open left half-plane:

```{math}
\operatorname{Re}(p_i)<0\qquad\text{for every pole }p_i.
```

Identify the poles from $D(s)=0$ **after canceling common numerator and denominator factors**. A pole on the imaginary axis, including the origin, does not satisfy the condition.
:::

Poles in the open left half-plane produce decaying terms in the impulse response. A pole in the right half-plane produces a growing term, while imaginary-axis poles can allow the response to accumulate or resonate under a bounded input. The examples below illustrate these cases.

:::{admonition} Example: A stable first-order system
:class: example
:name: ch5-stability-first-order

Consider

```{math}
G(s)=\frac{1}{s+a},\qquad a>0.
```

Its only pole is $p=-a<0$, so the system is **BIBO stable**. For example, a unit step produces

```{math}
x(t)=\frac{1-e^{-at}}{a},
```

which remains bounded and approaches $1/a$. This particular response illustrates the behavior; the pole test establishes stability for every bounded input.
:::

:::{admonition} Example: A pole at the origin
:class: example
:name: ch5-stability-origin

Consider

```{math}
G(s)=\frac{1}{s(s+a)},\qquad a>0.
```

The poles are $p=0$ and $p=-a$. The pole at the origin means the system is **not BIBO stable**, even though the other pole lies in the left half-plane.

To see the failure directly, apply a unit step, which is bounded. Since $U(s)=1/s$,

```{math}
X(s)=\frac{1}{s^2(s+a)}
\quad\Longrightarrow\quad
x(t)=\frac{t}{a}-\frac{1-e^{-at}}{a^2}.
```

The term $t/a$ grows without bound. Thus, one bounded input is enough to demonstrate the failure of BIBO stability.
:::

:::{admonition} Example: Imaginary-axis poles and resonance
:class: example
:name: ch5-stability-resonance

Consider

```{math}
G(s)=\frac{s}{s^2+\omega^2},\qquad \omega>0.
```

The poles are $p=\pm i\omega$, on the imaginary axis, so the system is **not BIBO stable**. Its impulse response is $\cos(\omega t)$, which is bounded but does not decay. A bounded impulse response alone is not sufficient for BIBO stability.

Apply the bounded input $u(t)=\sin(\omega t)$. Then

```{math}
X(s)=\frac{s\omega}{(s^2+\omega^2)^2}
\quad\Longrightarrow\quad
x(t)=\frac{t}{2}\sin(\omega t).
```

The oscillation amplitude grows with time. This is **resonance**: an input at the undamped natural frequency builds up a response instead of producing a bounded oscillation.
:::

:::{admonition} Example: A right-half-plane pole
:class: example
:name: ch5-stability-right-half-plane

Consider

```{math}
G(s)=\frac{(s-2)(s+5)}{(s^2+6s+13)(s+4)(s-1)}.
```

The denominator factors give poles at $p=-3\pm2i$, $p=-4$, and $p=1$. None cancels with a numerator factor. The single pole at $p=1$ is enough to conclude that the system is **not BIBO stable**: not every pole has a negative real part. A bounded unit step excites a growing term proportional to $e^t$ in the output.
:::

This pole test concerns input-output stability. As noted in Chapter 4, canceled modes can remain in the full system's internal dynamics, so BIBO stability of a reduced transfer function does not by itself establish that every internal state response decays.

## Knowledge check

```{exercise} Knowledge check
:label: ch5-knowledge-check

1. What distinguishes the transient response from the steady-state response? Must the steady-state response be a constant?
2. A standard underdamped second-order system has poles at $-2\pm3i$. Find $\sigma$, $\omega_d$, $\omega_n$, and $\zeta$. What are its peak time and approximate $2\%$ settling time?
3. Why is the first time a response enters the $2\%$ band not necessarily its settling time? What two crossing times define the rise-time convention used in this chapter?
4. For $G(s)=8/(s^2+2s+4)$, find the static gain and the final response to a step of amplitude $3$ from zero initial state. What justifies treating the static gain as a final-value multiplier?
5. Suppose $X(s)=1/[s(s^2+1)]$. Evaluating $\lim_{s\to0}sX(s)$ gives $1$. Does this establish that $x(t)$ approaches $1$? Check the final-value theorem's condition.
6. Which of the following causal systems are BIBO stable: $1/(s+2)$, $1/[s(s+2)]$, $1/(s^2+4)$, and $1/(s-1)$? Does observing one bounded output establish BIBO stability?
7. The transfer function $(s-1)/[(s-1)(s+2)]$ reduces to $1/(s+2)$. What can we conclude about its input-output stability? Does this prove that every internal state response decays?
```

:::{admonition} Solutions: Knowledge check
:class: dropdown

1. **The transient dies away; the steady-state response describes the behavior that remains.** The latter can be a constant for a step input or an ongoing sinusoid for a sinusoidal input.
2. **$\sigma=2$, $\omega_d=3$, $\omega_n=\sqrt{13}$, and $\zeta=2/\sqrt{13}$.** The peak time is $t_p=\pi/3$ s, and the usual settling-time estimate is $t_s\approx4/\sigma=2$ s. The settling-time result is an approximation for the standard model.
3. **The response must enter the band and stay there.** It may leave again during a later oscillation. The rise time is $t_{90}-t_{10}$, using the first crossings of $90\%$ and $10\%$ of the final value.
4. **$G(0)=2$, so the final displacement is $3G(0)=6$.** The poles are $-1\pm i\sqrt{3}$, so the transient decays and the final-value theorem applies to this step response.
5. **No.** Here $sX(s)=1/(s^2+1)$ has imaginary-axis poles, so the theorem does not apply. In fact, $x(t)=1-\cos t$, which keeps oscillating and has no final value.
6. **Only $1/(s+2)$ is BIBO stable.** The others have a pole at the origin, imaginary-axis poles, or a RHP pole, respectively. BIBO stability requires a bounded output for every bounded input from zero initial state; one bounded response is insufficient.
7. **The reduced input-output map is BIBO stable.** Cancellation can hide an unstable internal mode at $s=1$, so the reduced transfer function alone does not establish decay of every internal state response.
:::
