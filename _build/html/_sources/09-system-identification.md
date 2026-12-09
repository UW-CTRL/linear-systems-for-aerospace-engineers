# System identification

```{note}
Before starting this chapter, make sure you have a solid understanding of [Bode plots](08-bode-plot-sketching.md), particularly how gains, poles, and zeros contribute to the magnitude and phase plots. Here we will work backward from those plots to infer a transfer function, which will be challenging without a firm grasp of the sketching rules.
```

In many real-world engineering problems, the parameters needed to describe a system are unknown or known only approximately. An aircraft's lift and drag coefficients may need to be determined experimentally, a vehicle's mass may change with its payload, or the friction and damping parameters of a mechanism may be difficult to calculate. Even when we know the form of the governing equations, we often need to perform experiments and collect data to estimate the values that belong in those equations. **System identification** is the process of using measured system behavior to estimate a model and its parameters.

These estimates rely on physical principles that tell us how we expect the measurements to behave. For example, Newton's laws relate applied forces to motion, while spring and damping models describe how forces depend on displacement and velocity. Such relationships provide a model structure: they describe how the unknown parameters affect the response. Experimental measurements then help us determine parameter values that make the model agree with the observed behavior.

In this chapter, we use what we know about the frequency response of LTI systems to guide that estimation. For a stable LTI system, a sinusoidal input produces a sinusoidal steady-state output at the same frequency. By measuring the output-to-input amplitude ratio and the phase shift after transients have decayed, we can estimate $G(i\omega)$ at the input frequency. Repeating this experiment over a range of frequencies lets us construct a **Bode plot from experimental data**. We then use its gain, slopes, corner frequencies, and phase transitions to infer a candidate transfer function and estimate its parameters. Instead of starting with a transfer function and predicting the response, we start with the measured response and work toward a transfer function, checking the resulting model against additional measurements.

## Inferring a transfer function from a Bode plot

There is no additional theory to develop in this section. The task depends on your familiarity with the Bode plot sketching rules: we now apply those rules in reverse. We will work through three examples, reading each plot from left to right and identifying the features that help us choose a transfer function.

Begin with the starting magnitude, magnitude slope, and phase. Then look for changes in slope and the corresponding phase transitions. A downward magnitude-slope change suggests a pole, while an upward change suggests a zero. The phase helps determine whether that root belongs in the LHP or RHP, once we account for the gain's sign and the other blocks already identified. For example, the LHP pole contributes a phase decrease, whereas the RHP-pole block used in Chapter 8 contributes an increase. A magnitude plot alone cannot distinguish them.

The plots below are idealized so that the features are easy to read. The dashed lines show the asymptotic magnitude and rough phase sketches used to interpret the smooth response curves. Our goal is a simple transfer function that agrees with **both** plots. After identifying its blocks, use a magnitude value to determine the gain, then check the complete model against the remaining features.

<!-- Adapted from module_02.pdf, PDF page 79 (slide 83). -->
::::{admonition} Example 1: A pole followed by a zero
:class: example
:name: ch9-example-pole-zero

Consider the magnitude and phase curves in {numref}`fig-ch9-sysid-pole-zero`.

```{figure} figs/sysid-pole-zero.svg
:name: fig-ch9-sysid-pole-zero
:alt: Bode response starting near one hundred decibels and zero degrees. Magnitude changes from flat to minus twenty decibels per decade at 0.01 radians per second, then becomes flat near forty decibels above ten radians per second. Phase decreases near the first corner and increases near the second.
:width: 100%
:align: center

An idealized response with corners at $0.01$ and $10$ rad/s. Read the starting values and the changes in magnitude slope and phase together.
```

**Interesting features, from left to right:**

| Feature | What we notice | What it suggests |
| --- | --- | --- |
| Low frequencies | The magnitude is flat near $100$ dB and the phase is near $0^\circ$. | A finite positive low-frequency gain, with no net integrator or differentiator contribution. |
| Near $0.01$ rad/s | The magnitude slope changes from $0$ to $-20$ dB per decade, accompanied by a phase decrease. | An LHP pole at $s=-0.01$. |
| Between the corners | The magnitude falls at approximately $-20$ dB per decade, and the phase approaches $-90^\circ$ before the next transition becomes important. | The pole dominates this part of the response. |
| Near $10$ rad/s | The magnitude slope increases by $20$ dB per decade, becoming flat, while the phase rises. | An LHP zero at $s=-10$. A RHP zero would contribute a phase decrease instead. |
| High frequencies | The magnitude approaches $40$ dB and the phase returns toward $0^\circ$. | One pole and one zero give equal numerator and denominator degrees, consistent with a flat final magnitude. |

**Build the model.** The corner locations suggest

```{math}
G(s)=K\frac{s+10}{s+0.01},
```

with $K>0$ to give the observed low-frequency phase. To find $K$, convert the starting magnitude from decibels to a linear ratio:

```{math}
100=20\log_{10}|G(0)|
\quad\Longrightarrow\quad |G(0)|=10^5.
```

For frequencies well below $0.01$ rad/s, the model gives $G(i\omega)\approx K(10/0.01)=1000K$. Therefore $1000K=10^5$, so $K=100$. The identified transfer function, in unnormalized and normalized forms, is

```{math}
\boxed{G(s)=100\frac{s+10}{s+0.01}
=10^5\frac{1+s/10}{1+s/0.01}.}
```

The coefficient $100$ in the unnormalized form is different from the normalized gain $10^5$. Extracting the constants from the pole and zero factors accounts for that difference.

**Check the other end.** At high frequency, $G(i\omega)\approx100$, giving $20\log_{10}100=40$ dB and phase $0^\circ$. Both match the right-hand end of the plot.

::::

<!-- Adapted from module_02.pdf, PDF page 80 (slide 84). -->
::::{admonition} Example 2: An integrator changes the starting behavior
:class: example
:name: ch9-example-integrator-pole-zero

Now consider {numref}`fig-ch9-sysid-integrator-pole-zero`. The nonzero corners resemble those in the first example, but the starting slope and phase are different.

```{figure} figs/sysid-integrator-pole-zero.svg
:name: fig-ch9-sysid-integrator-pole-zero
:alt: Bode response starting at about one hundred eighty decibels at one ten-thousandth radian per second, with phase near minus ninety degrees. Magnitude initially falls at twenty decibels per decade, steepens to forty at 0.01 radians per second, and returns to twenty above ten. Phase falls toward minus one hundred eighty degrees and then returns toward minus ninety.
:width: 100%
:align: center

The initial magnitude slope and phase reveal a pole at the origin before either nonzero corner is reached.
```

**Interesting features, from left to right:**

| Feature | What we notice | What it suggests |
| --- | --- | --- |
| Left edge, $\omega=10^{-4}$ rad/s | The magnitude is approximately $180$ dB, is already falling at $-20$ dB per decade, and the phase is near $-90^\circ$. | An integrator and a positive gain. The $180$ dB value is measured at a specified positive frequency, rather than being a finite static gain. |
| Near $0.01$ rad/s | The magnitude slope changes from $-20$ to $-40$ dB per decade, and the phase decreases further. | An additional LHP pole at $s=-0.01$. |
| Between the corners | The slope is approximately $-40$ dB per decade, and the phase approaches $-180^\circ$. | Two pole contributions are active: the integrator and the nonzero pole. |
| Near $10$ rad/s | The slope increases from $-40$ to $-20$ dB per decade, accompanied by a phase increase. | An LHP zero at $s=-10$. |
| High frequencies | The magnitude keeps falling at $-20$ dB per decade and the phase returns toward $-90^\circ$. | Two poles and one zero, consistent with one net pole at high frequency. |

**Build the model.** These features suggest

```{math}
G(s)=K\frac{s+10}{s(s+0.01)},
\qquad K>0.
```

There is a pole at the origin, so we cannot use $G(0)$ to find a finite starting level. Instead, use the magnitude at $\omega=10^{-4}$ rad/s. Since this frequency is well below $0.01$ rad/s,

```{math}
|G(i\omega)|\approx\frac{10K}{0.01\omega}
=\frac{1000K}{\omega}.
```

At $\omega=10^{-4}$, this becomes $10^7K$. Reading approximately $180$ dB from the plot gives

```{math}
10^7K\approx10^{180/20}=10^9,
\qquad K\approx100.
```

Thus, the inferred model is

```{math}
\boxed{G(s)=100\frac{s+10}{s(s+0.01)}
=10^5\frac{1+s/10}{s(1+s/0.01)}.}
```

**Check the other end.** At high frequency, $G(i\omega)\approx100/(i\omega)$. Its magnitude slope is $-20$ dB per decade and its phase is $-90^\circ$, matching the plot. The starting phase is also consistent: the normalized nonzero factors approach one, leaving the integrator's $-90^\circ$ contribution.

The integrator makes this model non-BIBO-stable. As discussed in Chapter 7, its algebraic frequency response still describes a sinusoidal particular response, although the complete response need not approach that sinusoid.

::::

<!-- Adapted from module_02.pdf, PDF page 81 (slide 85). -->
::::{admonition} Example 3: Two poles followed by a zero
:class: example
:name: ch9-example-two-poles-zero

The response in {numref}`fig-ch9-sysid-two-poles-zero` has three nonzero corners. Follow the **change** in slope at each one, rather than interpreting the total slope as a new block's contribution.

```{figure} figs/sysid-two-poles-zero.svg
:name: fig-ch9-sysid-two-poles-zero
:alt: Bode response starting near twenty decibels and zero degrees. Corners at two and two hundred radians per second change the magnitude slope to minus twenty and then minus forty decibels per decade. A corner at five thousand changes it back to minus twenty. Phase decreases across the two pole transitions, then rises toward minus ninety degrees.
:width: 100%
:align: center

Two downward slope changes and one upward change suggest two poles and a zero. The phase transitions determine their LHP or RHP interpretation.
```

**Interesting features, from left to right:**

| Feature | What we notice | What it suggests |
| --- | --- | --- |
| Low frequencies | The magnitude is flat near $20$ dB and the phase is near $0^\circ$. | A finite positive low-frequency gain of approximately $10$, with no net origin contribution. |
| Near $2$ rad/s | The magnitude slope changes from $0$ to $-20$ dB per decade, while the phase decreases. | An LHP pole at $s=-2$. |
| Near $200$ rad/s | The slope changes from $-20$ to $-40$ dB per decade, with another phase decrease. | A second LHP pole at $s=-200$. Its added slope is $-20$, not $-40$ dB per decade. |
| Near $5000$ rad/s | The slope increases from $-40$ to $-20$ dB per decade, while the phase is recovering toward $-90^\circ$. | An LHP zero at $s=-5000$. Its phase contribution is positive, even though the total phase remains negative. |
| High frequencies | The final slope is $-20$ dB per decade and the phase tends toward $-90^\circ$. | Two poles and one zero, consistent with the three identified corners. |

The phase transitions overlap: the second pole's transition spans approximately $20$ to $2000$ rad/s, while the zero's spans $500$ to $50{,}000$ rad/s. Thus, the combined phase need not turn upward exactly at the zero's corner. Look for its positive contribution within the overall trend, and check the sum of the proposed block phases.

**Build the model.** The corner frequencies and phase directions suggest

```{math}
G(s)=K\frac{s+5000}{(s+2)(s+200)},
\qquad K>0.
```

The starting magnitude gives $|G(0)|\approx10^{20/20}=10$. At frequencies well below $2$ rad/s,

```{math}
G(i\omega)\approx K\frac{5000}{2(200)}=12.5K.
```

Therefore $12.5K\approx10$, giving $K\approx0.8$. In unnormalized and normalized forms,

```{math}
\boxed{G(s)=0.8\frac{s+5000}{(s+2)(s+200)}
=10\frac{1+s/5000}{(1+s/2)(1+s/200)}.}
```

**Check the other end.** At high frequency, $G(i\omega)\approx0.8/(i\omega)$, giving the observed $-20$ dB-per-decade slope and $-90^\circ$ phase limit. Adding the two LHP-pole phase changes and the LHP-zero phase change gives $-90^\circ-90^\circ+90^\circ=-90^\circ$, so the root locations agree with the phase as well as the magnitude.

::::
