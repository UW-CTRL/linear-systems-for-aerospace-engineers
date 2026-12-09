# Bode plot sketching

Recall from Chapter 7 that a stable LTI system $G(s)$ responds to a sinusoidal input with a sinusoidal steady-state output at the same frequency. The output's amplitude is scaled by $|G(i\omega)|$, and its phase is shifted by $\angle G(i\omega)$. Both quantities depend on $\omega$, the angular frequency of the input. Knowing their values at one frequency therefore tells us only part of the story: a system may amplify inputs at some frequencies and attenuate them at others, with a phase shift that also changes with frequency.

To see how the system behaves across a range of input frequencies, we plot the magnitude and phase of $G(i\omega)$ as functions of $\omega$. These two plots, shown together, are called **Bode plots**. The **magnitude plot** shows $20\log_{10}|G(i\omega)|$, conventionally expressed in decibels, while the **phase plot** shows $\angle G(i\omega)$, usually in degrees. Both use a logarithmic frequency axis, allowing us to examine a wide range of frequencies on the same figure.

We could evaluate $G(i\omega)$ numerically at many frequencies and plot the results. But this would be quite tedious since the relationship is extremely nonlinear. In this chapter, we will develop rules for **sketching** the magnitude and phase. The keyword here is **sketching** in that the plots will be an approximation. If you need the exact values for a specific frequency, you can evaluate $|G(i\omega)|$ and $\angle G(i\omega)$ exactly.

The key to sketching Bode plots is to factor a transfer function into simple terms associated with its gain, poles, and zeros. We call these factors **building blocks** because their individual magnitude and phase contributions can be combined to construct the overall Bode plot. Logarithms turn products and quotients of magnitudes into sums and differences, while the phases of the factors also add or subtract. We will first establish how to combine these building blocks, then learn to sketch each type separately.

For a review of the logarithm identities used in this chapter, see {ref}`logarithm-rules-reference`.

## Combining building blocks

Before studying individual building blocks, let us establish how their Bode plots combine. Suppose a transfer function can be factored as

```{math}
G(s)=G_1(s)G_2(s).
```

We can think of $G_1$ and $G_2$ as two simpler building blocks. Evaluating both at the **same angular frequency** gives

```{math}
G(i\omega)=G_1(i\omega)G_2(i\omega).
```

The rules below apply at frequencies where both factors are finite and nonzero.

### Magnitudes add when expressed in decibels

The magnitude of a product is the product of the magnitudes:

```{math}
|G(i\omega)|=|G_1(i\omega)|\,|G_2(i\omega)|.
```

Taking the base-ten logarithm and applying the product rule gives

```{math}
\begin{aligned}
20\log_{10}|G(i\omega)|
&=20\log_{10}\bigl(|G_1(i\omega)|\,|G_2(i\omega)|\bigr)\\
&=20\log_{10}|G_1(i\omega)|
+20\log_{10}|G_2(i\omega)|.
\end{aligned}
```

Thus, if $M_{\mathrm{dB}}$, $M_{1,\mathrm{dB}}$, and $M_{2,\mathrm{dB}}$ denote the corresponding magnitudes in decibels,

```{math}
:label: eq-ch8-building-block-magnitude
M_{\mathrm{dB}}(\omega)
=M_{1,\mathrm{dB}}(\omega)+M_{2,\mathrm{dB}}(\omega).
```

The magnitudes **multiply on a linear scale** but **add on the decibel scale**. This is the main advantage of using logarithms for the magnitude plot.

### Phases add

Write each building block in polar form:

```{math}
G_1(i\omega)=|G_1(i\omega)|e^{i\phi_1(\omega)},
\qquad
G_2(i\omega)=|G_2(i\omega)|e^{i\phi_2(\omega)}.
```

Multiplying the two expressions gives

```{math}
G(i\omega)=|G_1(i\omega)|\,|G_2(i\omega)|
e^{i[\phi_1(\omega)+\phi_2(\omega)]}.
```

The phase of the product is therefore the sum of the phases:

```{math}
:label: eq-ch8-building-block-phase
\angle G(i\omega)=\angle G_1(i\omega)+\angle G_2(i\omega).
```

Angles are understood modulo $2\pi$ radians, or $360^\circ$ when expressed in degrees. When combining phase sketches, use a consistent phase convention; equivalent angles may differ by a full revolution.

### Build the overall sketch

At each frequency, add the **vertical values** of the two magnitude plots in decibels, and separately add the vertical values of the two phase plots. The horizontal frequency coordinate stays the same. For example, if the two blocks contribute $20$ dB and $-6$ dB at a particular frequency, the combined magnitude is $14$ dB. If their phase contributions there are $30^\circ$ and $-75^\circ$, the combined phase is $-45^\circ$.

The same rules extend to any number of factors: add all their decibel magnitudes and all their phases at each frequency. A factor in the denominator contributes with a minus sign, since taking a reciprocal negates both its decibel magnitude and its phase.

These combination rules are **exact**. The approximation in Bode sketching comes from simplifying the shape of each building block's contribution. We will now study those building blocks separately, then use their sketches to construct the Bode plot of a complete transfer function.

## Sketching from asymptotic behavior

How do we sketch the contribution of a building block without evaluating its magnitude and phase at many frequencies? We begin with its **asymptotic behavior**: the simpler expressions that describe it at very low and very high frequencies. For a pole or zero with a nonzero characteristic frequency, “low” and “high” mean small or large **relative to that frequency**. The resulting limiting curves are called **asymptotes**.

Away from the transition region, one term in the building block often dominates the others. This lets us approximate the magnitude and phase with simple expressions. On a Bode magnitude plot, these expressions commonly become straight lines. We then connect the low- and high-frequency behavior with an approximate transition. The following example illustrates this process before we develop the rules for individual building blocks.

:::{admonition} Example: A first-order pole
:class: example
:name: ch8-example-first-order-asymptotes

Consider

```{math}
G(s)=\frac{1}{s+1}.
```

The pole is at $s=-1$, and its magnitude gives the **corner frequency**, $\omega_c=1$ rad/s. Define the dimensionless frequency ratio $r=\omega/\omega_c$. The frequency response and its magnitude and phase can then be written as

```{math}
G(i\omega)=\frac{1}{1+ir},
\qquad
|G(i\omega)|=\frac{1}{\sqrt{1+r^2}},
\qquad
\phi(\omega)=\angle G(i\omega)=-\tan^{-1}r.
```

The exact magnitude in decibels is

```{math}
M_{\mathrm{dB}}(\omega)
=20\log_{10}\left(\frac{1}{\sqrt{1+r^2}}\right)
=-10\log_{10}(1+r^2).
```

**Low frequencies, $\omega\ll\omega_c$.** Here $r\ll1$, so the constant term dominates: $1+ir\approx1$. Therefore,

```{math}
G(i\omega)\approx1,
\qquad M_{\mathrm{dB}}(\omega)\approx0\ \mathrm{dB},
\qquad \phi(\omega)\approx0^\circ.
```

The low-frequency magnitude asymptote is a horizontal line at $0$ dB, and the phase approaches $0^\circ$.

**High frequencies, $\omega\gg\omega_c$.** Now $r\gg1$, so the frequency-dependent term dominates: $1+ir\approx ir$. Thus,

```{math}
G(i\omega)\approx\frac{1}{ir}=-\frac{i}{r},
\qquad |G(i\omega)|\approx\frac{1}{r}.
```

The high-frequency asymptotes are consequently

```{math}
M_{\mathrm{dB}}(\omega)\approx-20\log_{10}\left(\frac{\omega}{\omega_c}\right),
\qquad \phi(\omega)\approx-90^\circ.
```

Every factor-of-ten increase in frequency reduces this magnitude approximation by $20$ dB. It is therefore a straight line with slope **$-20$ dB per decade**. The phase approaches $-90^\circ$ because $1/(ir)$ lies on the negative imaginary axis.

**Connect the asymptotes near the corner frequency.** The two magnitude asymptotes intersect at $\omega=\omega_c$, giving the sketch

```{math}
M_{\mathrm{dB}}(\omega)\approx
\begin{cases}
0, & \omega\leq\omega_c,\\
-20\log_{10}(\omega/\omega_c), & \omega>\omega_c.
\end{cases}
```

This intersection is not an exact point on the magnitude curve. At the corner frequency,

```{math}
|G(i\omega_c)|=\frac{1}{\sqrt{2}},
\qquad M_{\mathrm{dB}}(\omega_c)=-10\log_{10}2\approx-3.01\ \mathrm{dB},
\qquad \phi(\omega_c)=-45^\circ.
```

The corner marks a transition, not a singularity of $G(i\omega)$. For the phase sketch, the convention is to start the transition one decade below the corner frequency and end it one decade above, joining the two phase asymptotes with a straight line.

```{figure} figs/bode-first-order-asymptotes.svg
:name: fig-ch8-first-order-asymptotes
:alt: Exact and approximate Bode plots for G(s) equals 1 divided by s plus 1. The magnitude sketch is flat at zero decibels below one radian per second and decreases at twenty decibels per decade above it. The exact magnitude is minus 3.01 decibels at the corner. A horizontal double-headed arrow spans 0.1 to 1 radian per second and labels this tenfold frequency increase as one decade. The phase approaches zero degrees at low frequency and minus ninety degrees at high frequency, with a straight-line phase sketch between 0.1 and 10 radians per second.
:width: 100%
:align: center

Exact frequency response and straight-line sketches for $G(s)=1/(s+1)$. The vertical line marks $\omega_c=1$ rad/s. The labeled span from $0.1$ to $1$ rad/s illustrates **one decade**, a tenfold increase in frequency. The magnitude sketch follows the low- and high-frequency asymptotes; the phase sketch connects its limiting values over two decades. The differences near the corner show where these approximations matter most.
```
:::

We will use this same approach for the building blocks that follow: identify the dominant terms at low and high frequencies, find the corresponding magnitude and phase behavior, and sketch the transition between them. The combination rules then let us assemble those individual sketches into the overall Bode plot.

## Individual building blocks

We now apply this procedure to ten basic factors. Throughout this section, $\omega>0$, $a>0$ sets a nonzero corner frequency for a first-order factor, and $K>0$ denotes a positive gain magnitude.

Recall that $r$ is the **normalized frequency**: the ratio of the input frequency to the corner frequency. For each first-order pole or zero, $\omega_c=a$, so

```{math}
r=\frac{\omega}{\omega_c}=\frac{\omega}{a}.
```

Thus, $r\ll1$ means well below the corner, $r=1$ means at the corner, and $r\gg1$ means well above it. The pole and zero plots use $r=\omega/\omega_c$ on the horizontal axis, with the corner at one in the center. The factors $a/(s\pm a)$ and $(s\pm a)/a$ are **normalized** so that their low-frequency magnitude approaches one. Any additional constant multiplier is handled as a separate gain block.

For each block, we calculate the exact magnitude $|G(i\omega)|$, decibel magnitude $M_{\mathrm{dB}}(\omega)$, and phase $\phi(\omega)=\angle G(i\omega)$, then examine the limits. In the plots, the solid curves show the exact expressions and the dashed orange curves show the sketches. For constant gains, integrators, and differentiators, the magnitude and phase plots are already straight lines, so the sketches are exact.

To check the phase geometrically, plot $G(i\omega)$ as a point in the complex plane and draw a vector from the origin to that point. The vector's angle, measured from the positive real axis, is the phase. Follow the point as frequency increases: counterclockwise rotation of this vector increases the phase, while clockwise rotation decreases it, using a continuous phase branch. For the nonzero poles and zeros, try $r=0.1$, $1$, and $10$ to see the progression below, at, and above the corner. For gains, integrators, and differentiators, vary $\omega$ directly; these blocks have no nonzero corner frequency. If a curve approaches the origin, infer its limiting phase from the direction of approach, since the angle at the origin itself is undefined.

Some individual factors are not BIBO stable or are not proper transfer functions on their own. We can still calculate their Bode contributions algebraically wherever $G(i\omega)$ is finite. As discussed in Chapter 7, interpreting the result as an attracting sinusoidal steady state requires checking the stability of the complete system.

### Constant positive gain

For $G(s)=K$ with $K>0$,

```{math}
\begin{aligned}
G(i\omega)&=K, & |G(i\omega)|&=K,\\
M_{\mathrm{dB}}(\omega)&=20\log_{10}K, & \phi(\omega)&=0^\circ.
\end{aligned}
```

**Complex-plane view.** For every frequency, $G(i\omega)$ is the same point $(K,0)$ on the positive real axis. The vector from the origin neither moves nor rotates, confirming that the phase stays at $0^\circ$.

Neither expression depends on frequency. The low- and high-frequency limits are therefore identical:

```{math}
\begin{aligned}
\omega\to0^+:&\quad |G(i\omega)|\to K,\quad \phi(\omega)\to0^\circ,\\
\omega\to\infty:&\quad |G(i\omega)|\to K,\quad \phi(\omega)\to0^\circ.
\end{aligned}
```

**Sketch.** Draw a horizontal magnitude line at $20\log_{10}K$ dB and a horizontal phase line at $0^\circ$. There is no corner frequency. For example, $K=10$ contributes $20$ dB at every frequency.

```{figure} figs/bode-block-positive-gain.svg
:name: fig-ch8-block-positive-gain
:alt: Bode plots of a positive constant gain of ten. Magnitude is twenty decibels and phase is zero degrees at every positive frequency.
:width: 100%
:align: center

Positive gain, illustrated with $K=10$. Both horizontal lines are exact.
```

### LHP pole

A real pole at $s=-a$ lies in the **left half-plane (LHP)**. Its normalized building block is

```{math}
G(s)=\frac{a}{s+a}=\frac{1}{1+s/a},
\qquad G(i\omega)=\frac{1}{1+ir}=\frac{1-ir}{1+r^2}.
```

The exact magnitude and phase are

```{math}
\begin{aligned}
|G(i\omega)|&=\frac{1}{\sqrt{1+r^2}},\\
M_{\mathrm{dB}}(\omega)&=-10\log_{10}(1+r^2),\\
\phi(\omega)&=-\tan^{-1}r.
\end{aligned}
```

**Complex-plane view.** The real and imaginary parts are $1/(1+r^2)$ and $-r/(1+r^2)$. As $r$ increases from zero, the point leaves $(1,0)$, passes through $(1/2,-1/2)$ at $r=1$, and approaches the origin through the fourth quadrant along a lower semicircle. The vector from the origin rotates clockwise, so its phase decreases from $0^\circ$ toward $-90^\circ$. At $r=1$, the equal positive real and negative imaginary parts give $-45^\circ$.

**Low frequencies, $\omega\ll a$.** Since $r\ll1$, $G(i\omega)\approx1$. The magnitude approaches one, or $0$ dB, and the phase approaches $0^\circ$.

**High frequencies, $\omega\gg a$.** Since $r\gg1$,

```{math}
G(i\omega)\approx\frac{1}{ir}=-\frac{i}{r},
\qquad M_{\mathrm{dB}}(\omega)\approx-20\log_{10}(\omega/a),
\qquad \phi(\omega)\to-90^\circ.
```

**Sketch.** The magnitude is flat at $0$ dB below $a$ and falls at $-20$ dB per decade above $a$. The phase transitions from $0^\circ$ to $-90^\circ$, starting one decade below $a$ and ending one decade above. At $\omega=a$, the exact magnitude is $-3.01$ dB and the phase is $-45^\circ$.

```{figure} figs/bode-block-negative-pole.svg
:name: fig-ch8-block-negative-pole
:alt: Exact and sketched Bode plots for a normalized left-half-plane pole. Magnitude is approximately zero decibels below the corner and decreases at twenty decibels per decade above it. Phase transitions from zero to minus ninety degrees.
:width: 100%
:align: center

A LHP pole plotted against $\omega/\omega_c$, where $\omega_c=a$. The corner is at one for any value of $a$.
```

### LHP zero

A real zero at $s=-a$ also lies in the left half-plane. Its normalized building block is

```{math}
G(s)=\frac{s+a}{a}=1+\frac{s}{a},
\qquad G(i\omega)=1+ir.
```

The exact magnitude and phase are

```{math}
\begin{aligned}
|G(i\omega)|&=\sqrt{1+r^2},\\
M_{\mathrm{dB}}(\omega)&=10\log_{10}(1+r^2),\\
\phi(\omega)&=\tan^{-1}r.
\end{aligned}
```

**Complex-plane view.** The point $G(i\omega)=1+ir$ moves straight upward along the line $\operatorname{Re}G=1$ as $r$ increases. It starts near $(1,0)$ and passes through $(1,1)$ at $r=1$. Although the point follows a straight line, the vector from the origin rotates counterclockwise: the phase increases from $0^\circ$, through $45^\circ$, toward $90^\circ$.

**Low frequencies, $\omega\ll a$.** The constant term dominates, so $G(i\omega)\approx1$. The magnitude approaches one, or $0$ dB, and the phase approaches $0^\circ$.

**High frequencies, $\omega\gg a$.** The frequency-dependent term dominates:

```{math}
G(i\omega)\approx ir,
\qquad M_{\mathrm{dB}}(\omega)\approx20\log_{10}(\omega/a),
\qquad \phi(\omega)\to90^\circ.
```

**Sketch.** The magnitude is flat at $0$ dB below $a$ and rises at $20$ dB per decade above $a$. The phase transitions from $0^\circ$ to $90^\circ$, starting one decade below $a$ and ending one decade above. At $\omega=a$, the exact magnitude is $3.01$ dB and the phase is $45^\circ$. These contributions have the opposite signs to those of the normalized LHP pole because the two blocks are reciprocals.

```{figure} figs/bode-block-negative-zero.svg
:name: fig-ch8-block-negative-zero
:alt: Exact and sketched Bode plots for a normalized left-half-plane zero. Magnitude is approximately zero decibels below the corner and increases at twenty decibels per decade above it. Phase transitions from zero to ninety degrees.
:width: 100%
:align: center

A LHP zero plotted against $\omega/\omega_c$, where $\omega_c=a$. Its decibel magnitude and phase are the negatives of the corresponding LHP-pole contributions.
```

### Pure integrator

A pure integrator has a pole at the origin:

```{math}
G(s)=\frac{1}{s},
\qquad G(i\omega)=\frac{1}{i\omega}=-\frac{i}{\omega}.
```

For every $\omega>0$,

```{math}
|G(i\omega)|=\frac{1}{\omega},
\qquad \phi(\omega)=-90^\circ.
```

**Complex-plane view.** The point $G(i\omega)=-i/\omega$ lies on the negative imaginary axis. As $\omega$ increases, it moves toward the origin along that axis. Its distance from the origin decreases, but the vector's direction stays fixed, confirming the constant phase of $-90^\circ$.

To express the magnitude in decibels, choose a reference frequency $\omega_{\mathrm{ref}}=1$ rad/s and the corresponding magnitude reference $1/\omega_{\mathrm{ref}}$. Then

```{math}
M_{\mathrm{dB}}(\omega)
=20\log_{10}\left(\frac{1/\omega}{1/\omega_{\mathrm{ref}}}\right)
=-20\log_{10}\left(\frac{\omega}{\omega_{\mathrm{ref}}}\right).
```

This is the usual $-20\log_{10}\omega$ expression when $\omega$ is entered numerically in rad/s. Writing the reference explicitly keeps the logarithm's argument dimensionless, as explained in the logarithm appendix.

**Low-frequency limit.** As $\omega\to0^+$, the magnitude tends to infinity and the decibel magnitude tends to $+\infty$.

**High-frequency limit.** As $\omega\to\infty$, the magnitude tends to zero and the decibel magnitude tends to $-\infty$. The phase remains $-90^\circ$ in both limits.

**A pole at zero.** Another interpretation is that an integrator is the same type of real-pole factor discussed above, but with its pole at $s=0$: the factor $1/(s+a)$ becomes $1/s$ as $a\to0^+$. Its corner frequency has moved to zero. We cannot plot zero on a logarithmic frequency axis because $\log_{10}\omega\to-\infty$ as $\omega\to0^+$; we can think of it as being “infinitely far to the left of the plot.” Consequently, every positive frequency lies on the $-20$ dB-per-decade line, with phase $-90^\circ$. Choose any positive starting frequency $\omega_{\mathrm{start}}$, calculate the magnitude there using the expression above, and draw the falling line from that point. For example, starting at $0.01$ rad/s gives $40$ dB with our chosen reference. Choosing a different starting frequency simply shows a different portion of the same line.

**Sketch.** Draw a single magnitude line of slope $-20$ dB per decade, passing through $0$ dB at the reference frequency, and a horizontal phase line at $-90^\circ$. There is no finite corner or phase transition. The value $G(0)$ is undefined; these plots describe positive frequencies.

```{figure} figs/bode-block-integrator.svg
:name: fig-ch8-block-integrator
:alt: A pure integrator has a straight magnitude line decreasing at twenty decibels per decade and a constant phase of minus ninety degrees. The magnitude crosses zero decibels at the reference frequency of one radian per second.
:width: 100%
:align: center

Pure integrator. The magnitude uses the reference frequency $\omega_{\mathrm{ref}}=1$ rad/s. Both plotted lines are exact.
```

### Pure differentiator

A pure differentiator has a zero at the origin:

```{math}
G(s)=s,
\qquad G(i\omega)=i\omega.
```

For every $\omega>0$,

```{math}
|G(i\omega)|=\omega,
\qquad \phi(\omega)=90^\circ.
```

**Complex-plane view.** The point $G(i\omega)=i\omega$ moves away from the origin along the positive imaginary axis as $\omega$ increases. The vector grows longer without rotating, so the phase remains $90^\circ$.

Using the reference frequency $\omega_{\mathrm{ref}}=1$ rad/s and magnitude reference $\omega_{\mathrm{ref}}$ gives

```{math}
M_{\mathrm{dB}}(\omega)
=20\log_{10}\left(\frac{\omega}{\omega_{\mathrm{ref}}}\right).
```

**Low-frequency limit.** As $\omega\to0^+$, the magnitude tends to zero and the decibel magnitude tends to $-\infty$.

**High-frequency limit.** As $\omega\to\infty$, the magnitude and decibel magnitude tend to $+\infty$. The phase remains $90^\circ$ for every positive frequency.

**A zero at zero.** Similarly, a differentiator is the real-zero factor discussed above with its zero at $s=0$: the factor $s+a$ becomes $s$ as $a\to0^+$. Its corner frequency is zero, again “infinitely far to the left” on the logarithmic frequency axis. Every positive frequency therefore lies on the $20$ dB-per-decade line, with phase $90^\circ$. Choose a positive starting frequency $\omega_{\mathrm{start}}$, calculate the magnitude there, and draw the rising line from that point. For example, starting at $0.01$ rad/s gives $-40$ dB with our chosen reference. The starting frequency sets the visible range of the plot; the magnitude expression fixes the line's height.

**Sketch.** Draw a single magnitude line of slope $20$ dB per decade, passing through $0$ dB at the reference frequency, and a horizontal phase line at $90^\circ$. There is no finite corner or phase transition. This is an ideal differentiating factor; its gain grows without bound at high frequency.

```{figure} figs/bode-block-differentiator.svg
:name: fig-ch8-block-differentiator
:alt: A pure differentiator has a straight magnitude line increasing at twenty decibels per decade and a constant phase of ninety degrees. The magnitude crosses zero decibels at the reference frequency of one radian per second.
:width: 100%
:align: center

Pure differentiator, using $\omega_{\mathrm{ref}}=1$ rad/s. Its decibel magnitude and phase are the negatives of the pure-integrator contributions.
```

### Negative gain

Write a negative constant gain as $G(s)=-K$, where $K>0$. Then

```{math}
G(i\omega)=-K,
\qquad |G(i\omega)|=K,
\qquad M_{\mathrm{dB}}(\omega)=20\log_{10}K.
```

The frequency response lies on the negative real axis. We use the phase convention

```{math}
\phi(\omega)=-180^\circ.
```

The angle $180^\circ$ describes the same complex number; the choice between them is a phase-branch convention, rather than a different input-output behavior. In particular, a negative gain reverses the signal's sign without introducing a time delay.

**Complex-plane view.** For every frequency, the point remains at $(-K,0)$ on the negative real axis. The vector from the origin always points left and never rotates. This confirms a constant phase of $-180^\circ$ with our chosen convention, or equivalently $180^\circ$.

**Low- and high-frequency limits.** Both give magnitude $K$ and phase $-180^\circ$, since neither quantity depends on frequency.

**Sketch.** Draw a horizontal magnitude line at $20\log_{10}K$ dB and a horizontal phase line at $-180^\circ$. The magnitude is the same as for a positive gain of size $K$, but the phase differs by $180^\circ$.

```{figure} figs/bode-block-negative-gain.svg
:name: fig-ch8-block-negative-gain
:alt: A negative gain of minus ten has a constant magnitude of twenty decibels and a constant phase of minus one hundred eighty degrees.
:width: 100%
:align: center

Negative gain, illustrated with $G(s)=-10$. The phase could equivalently be shown at $180^\circ$.
```

### RHP pole

A real pole at $s=a$ lies in the **right half-plane (RHP)**. Use the normalized factor

```{math}
G(s)=\frac{a}{s-a},
\qquad G(i\omega)=\frac{1}{-1+ir}
=\frac{-1-ir}{1+r^2}.
```

The magnitude is the same as for the normalized LHP pole:

```{math}
|G(i\omega)|=\frac{1}{\sqrt{1+r^2}},
\qquad M_{\mathrm{dB}}(\omega)=-10\log_{10}(1+r^2).
```

The phase differs. For $r>0$, both the real and imaginary parts of $G(i\omega)$ are negative, placing it in the third quadrant. A continuous phase expression is

```{math}
\phi(\omega)=-\pi+\tan^{-1}r
\quad\text{(radians)}.
```

**Complex-plane view.** The real and imaginary parts are $-1/(1+r^2)$ and $-r/(1+r^2)$. As $r$ increases from zero, the point leaves $(-1,0)$, passes through $(-1/2,-1/2)$ at $r=1$, and approaches the origin through the third quadrant along a lower semicircle. The vector from the origin rotates counterclockwise from the negative real axis toward the negative imaginary axis. Thus, on our continuous branch, the phase increases from $-180^\circ$, through $-135^\circ$, toward $-90^\circ$.

**Low frequencies, $\omega\ll a$.** The frequency response approaches $-1$, so the magnitude approaches one, or $0$ dB, and the phase approaches $-180^\circ$.

**High frequencies, $\omega\gg a$.** The frequency response approaches $1/(ir)=-i/r$. Its magnitude approaches $a/\omega$, the decibel asymptote is $-20\log_{10}(\omega/a)$, and the phase approaches $-90^\circ$.

**Sketch.** The magnitude sketch is identical to that of the LHP pole: flat at $0$ dB below $a$, then $-20$ dB per decade above $a$. The phase rises from $-180^\circ$ to $-90^\circ$, with the transition starting one decade below $a$ and ending one decade above. At $\omega=a$, the exact magnitude is $-3.01$ dB and the phase is $-135^\circ$.

The starting phase depends on the sign in the chosen factor. Since $a/(s-a)=-1/(1-s/a)$, replacing it by $1/(1-s/a)$ would require a separate negative-gain block. The RHP pole also makes this block unstable, so its Bode curve describes an algebraic sinusoidal particular response rather than a generally attracting steady-state response.

```{figure} figs/bode-block-positive-pole.svg
:name: fig-ch8-block-positive-pole
:alt: A normalized right-half-plane pole has the same magnitude plot as a left-half-plane pole. Its phase rises from minus one hundred eighty degrees to minus ninety degrees and equals minus one hundred thirty-five degrees at the corner.
:width: 100%
:align: center

A RHP pole plotted against $\omega/\omega_c$, where $\omega_c=a$. The phase convention follows the factor $a/(s-a)$.
```

### RHP zero

A real zero at $s=a$ lies in the right half-plane. Its normalized factor is

```{math}
G(s)=\frac{s-a}{a},
\qquad G(i\omega)=-1+ir.
```

Its magnitude is the same as for the normalized LHP zero:

```{math}
|G(i\omega)|=\sqrt{1+r^2},
\qquad M_{\mathrm{dB}}(\omega)=10\log_{10}(1+r^2).
```

For $r>0$, the frequency response lies in the second quadrant, giving

```{math}
\phi(\omega)=\pi-\tan^{-1}r
\quad\text{(radians)}.
```

**Complex-plane view.** The point $G(i\omega)=-1+ir$ moves straight upward along the line $\operatorname{Re}G=-1$. It starts near $(-1,0)$ and passes through $(-1,1)$ at $r=1$. The vector from the origin rotates clockwise toward the positive imaginary axis, so its phase decreases from $180^\circ$, through $135^\circ$, toward $90^\circ$. Comparing this motion with the LHP-zero block explains why their phase transitions have opposite directions even though their magnitudes match.

**Low frequencies, $\omega\ll a$.** The frequency response approaches $-1$, so the magnitude approaches one, or $0$ dB, and the phase approaches $180^\circ$.

**High frequencies, $\omega\gg a$.** The frequency response approaches $ir$. The magnitude approaches $\omega/a$, the decibel asymptote is $20\log_{10}(\omega/a)$, and the phase approaches $90^\circ$.

**Sketch.** The magnitude is flat at $0$ dB below $a$ and rises at $20$ dB per decade above $a$, just as for the LHP zero. The phase falls from $180^\circ$ to $90^\circ$, with the transition starting one decade below $a$ and ending one decade above. At $\omega=a$, the exact magnitude is $3.01$ dB and the phase is $135^\circ$.

An equivalent continuous phase branch runs from $-180^\circ$ to $-270^\circ$; either branch describes the same frequency response. Also, $(s-a)/a=-(1-s/a)$: using the positive-DC-gain factor $1-s/a$ instead would require a separate negative gain. A RHP zero does not by itself make a complete transfer function unstable; that question is determined by its poles.

```{figure} figs/bode-block-positive-zero.svg
:name: fig-ch8-block-positive-zero
:alt: A normalized right-half-plane zero has the same magnitude plot as a left-half-plane zero. Its phase falls from one hundred eighty degrees to ninety degrees and equals one hundred thirty-five degrees at the corner.
:width: 100%
:align: center

A RHP zero plotted against $\omega/\omega_c$, where $\omega_c=a$. The magnitude matches that of the LHP zero, while the direction of the phase transition is reversed.
```

### Second-order poles

A pair of poles can be represented by the normalized second-order factor

```{math}
G(s)=\frac{\omega_n^2}{s^2+2\zeta\omega_n s+\omega_n^2}
=\frac{1}{(s/\omega_n)^2+2\zeta(s/\omega_n)+1}.
```

Recall that $\omega_n>0$ is the natural frequency and $\zeta$ is the damping ratio. We focus on $0<\zeta\leq1$: for $0<\zeta<1$, the poles are the complex conjugate pair $s=-\zeta\omega_n\pm i\omega_n\sqrt{1-\zeta^2}$; for $\zeta=1$, they coincide at $s=-\omega_n$. For $\zeta>1$, the two poles are real and can be sketched separately using the first-order blocks.

For this block, use $\omega_c=\omega_n$ as the corner frequency and define $r=\omega/\omega_n=\omega/\omega_c$. Substituting $s=i\omega$ gives

```{math}
G(i\omega)=\frac{1}{1-r^2+2i\zeta r}.
```

The exact magnitude and phase are

```{math}
\begin{aligned}
|G(i\omega)|&=\frac{1}{\sqrt{(1-r^2)^2+4\zeta^2r^2}},\\
M_{\mathrm{dB}}(\omega)&=-10\log_{10}\!\left[(1-r^2)^2+4\zeta^2r^2\right],\\
\phi(\omega)&=-\operatorname{atan2}(2\zeta r,\,1-r^2).
\end{aligned}
```

Here $\operatorname{atan2}(y,x)$ gives the angle of $x+iy$ in radians, accounting for its quadrant. This matters because $1-r^2$ changes sign at $r=1$; using an ordinary inverse tangent of the ratio without checking the quadrant would give the wrong phase above the corner.

**Complex-plane view.** Rationalizing the denominator gives

```{math}
G(i\omega)=\frac{1-r^2-2i\zeta r}{(1-r^2)^2+4\zeta^2r^2}.
```

As $r$ increases, the point starts near $(1,0)$ and moves through the fourth quadrant. At $r=1$, it crosses the negative imaginary axis at $-i/(2\zeta)$. For $r>1$, it lies in the third quadrant and approaches the origin with its vector pointing increasingly close to the negative real axis. The vector rotates clockwise throughout: the phase decreases from $0^\circ$, through $-90^\circ$, toward $-180^\circ$.

**Low frequencies, $r\ll1$.** The constant term dominates:

```{math}
G(i\omega)\approx1,
\qquad M_{\mathrm{dB}}(\omega)\to0\text{ dB},
\qquad \phi(\omega)\to0^\circ.
```

**High frequencies, $r\gg1$.** The quadratic term dominates:

```{math}
G(i\omega)\approx-\frac{1}{r^2},
\qquad M_{\mathrm{dB}}(\omega)\approx-40\log_{10}r,
\qquad \phi(\omega)\to-180^\circ.
```

Thus, two poles contribute twice the high-frequency slope and total phase change of one pole.

**At the corner, $r=1$.** The exact values are

```{math}
|G(i\omega_n)|=\frac{1}{2\zeta},
\qquad M_{\mathrm{dB}}(\omega_n)=-20\log_{10}(2\zeta),
\qquad \phi(\omega_n)=-90^\circ.
```

Unlike the first-order pole, the magnitude at the corner depends on damping. Small $\zeta$ produces a pronounced **resonant peak** near $\omega_n$, which the straight-line asymptotes miss. A peak occurs when $0<\zeta<1/\sqrt{2}$, at $\omega_r=\omega_n\sqrt{1-2\zeta^2}$. The peak frequency is below the corner frequency and approaches it for small damping. Smaller damping also makes the phase transition sharper.

**Sketch.** Draw a horizontal magnitude line at $0$ dB below $\omega_n$ and a line of slope $-40$ dB per decade above it. Use the exact corner magnitude to guide a correction near $\omega_n$, including a peak when appropriate. For a rough phase sketch, transition from $0^\circ$ to $-180^\circ$, starting one decade below the corner and ending one decade above, and pass through $-90^\circ$ at the corner. This phase line is a guide; the exact transition width depends on $\zeta$.

```{figure} figs/bode-block-second-order-poles.svg
:name: fig-ch8-block-second-order-poles
:alt: Normalized Bode plots for a second-order pole pair at damping ratios 0.1, 0.3, 0.7, and 1. Smaller damping produces a resonant peak and a sharper phase transition. The magnitude asymptote falls at forty decibels per decade above the corner, and phase tends to minus one hundred eighty degrees.
:width: 100%
:align: center

Second-order poles plotted against $\omega/\omega_c$, with $\omega_c=\omega_n$. Solid curves show the effect of damping; dashed curves show the basic sketches.
```

### Second-order zeros

The corresponding normalized second-order zero factor is the reciprocal of the pole block:

```{math}
G(s)=\frac{s^2+2\zeta\omega_n s+\omega_n^2}{\omega_n^2},
\qquad G(i\omega)=1-r^2+2i\zeta r,
\qquad r=\frac{\omega}{\omega_n}.
```

Again take $\omega_n>0$ and $0<\zeta\leq1$, with $\omega_c=\omega_n$. The zeros have the same locations as the poles in the previous block, so the underdamped case is a pair of complex conjugate zeros in the left half-plane.

The exact expressions are

```{math}
\begin{aligned}
|G(i\omega)|&=\sqrt{(1-r^2)^2+4\zeta^2r^2},\\
M_{\mathrm{dB}}(\omega)&=10\log_{10}\!\left[(1-r^2)^2+4\zeta^2r^2\right],\\
\phi(\omega)&=\operatorname{atan2}(2\zeta r,\,1-r^2).
\end{aligned}
```

Taking the reciprocal changes the signs of both the decibel magnitude and the phase. We can therefore obtain these plots by reflecting the second-order-pole plots about their respective $0$ dB and $0^\circ$ lines.

**Complex-plane view.** The real part is $1-r^2$ and the imaginary part is $2\zeta r$. As $r$ increases, the point starts near $(1,0)$ and moves upward and leftward through the first quadrant. At $r=1$, it crosses the positive imaginary axis at $2i\zeta$. It then enters the second quadrant, with the negative real part eventually dominating. The vector from the origin rotates counterclockwise: the phase increases from $0^\circ$, through $90^\circ$, toward $180^\circ$.

**Low frequencies, $r\ll1$.** The constant term dominates:

```{math}
G(i\omega)\approx1,
\qquad M_{\mathrm{dB}}(\omega)\to0\text{ dB},
\qquad \phi(\omega)\to0^\circ.
```

**High frequencies, $r\gg1$.** The quadratic term dominates:

```{math}
G(i\omega)\approx-r^2,
\qquad M_{\mathrm{dB}}(\omega)\approx40\log_{10}r,
\qquad \phi(\omega)\to180^\circ.
```

**At the corner, $r=1$.** The exact values are

```{math}
|G(i\omega_n)|=2\zeta,
\qquad M_{\mathrm{dB}}(\omega_n)=20\log_{10}(2\zeta),
\qquad \phi(\omega_n)=90^\circ.
```

For small damping, the pole block's resonant peak becomes a **dip** in the zero block's magnitude. A minimum occurs at $\omega_n\sqrt{1-2\zeta^2}$ when $0<\zeta<1/\sqrt{2}$. Its magnitude remains nonzero for $\zeta>0$; the zeros are off the imaginary axis.

**Sketch.** Draw a horizontal magnitude line at $0$ dB below $\omega_n$ and a line of slope $40$ dB per decade above it. Use the exact corner magnitude to guide the curve near $\omega_n$, adding a dip for small damping. Sketch the phase from $0^\circ$ to $180^\circ$, starting one decade below the corner and ending one decade above, and pass through $90^\circ$ at the corner. As with the pole pair, damping controls the actual sharpness of the transition. This zero factor is an ideal building block whose magnitude grows without bound at high frequency.

```{figure} figs/bode-block-second-order-zeros.svg
:name: fig-ch8-block-second-order-zeros
:alt: Normalized Bode plots for a second-order zero pair at damping ratios 0.1, 0.3, 0.7, and 1. Smaller damping produces a magnitude dip and a sharper phase transition. The magnitude asymptote rises at forty decibels per decade above the corner, and phase tends to one hundred eighty degrees.
:width: 100%
:align: center

Second-order zeros plotted against $\omega/\omega_c$, with $\omega_c=\omega_n$. Both the decibel magnitude and phase are the negatives of the corresponding pole-pair contributions.
```

### Building-block summary

The table below collects the basic sketch shapes. The shapes are schematic, and frequency increases from left to right in every thumbnail. Magnitude labels are in decibels, and endpoint labels indicate the limits as $\omega\to0^+$ and $\omega\to\infty$. Slopes apply to the slanted segments; horizontal segments have zero slope. The phase sketches use the two-decade transition convention.

Here $K>0$, $a>0$, and $Q(s)=(s/\omega_n)^2+2\zeta(s/\omega_n)+1$, with $\omega_n>0$ and $0<\zeta\leq1$. The RHP rows use the same factors and phase branches as above. The second-order magnitude sketches show only the asymptotes; damping-dependent peaks and dips are omitted.

| Building block | Magnitude sketch (dB) | Phase sketch |
| --- | --- | --- |
| **Positive gain**, $K$ | ![Constant magnitude of 20 log base ten K decibels, with zero slope.](figs/bode-summary-positive-gain-magnitude.svg) | ![Constant phase of zero degrees, with zero slope.](figs/bode-summary-positive-gain-phase.svg) |
| **LHP pole**, $a/(s+a)$ | ![Magnitude starts at zero decibels, then falls at twenty decibels per decade toward minus infinity.](figs/bode-summary-lhp-pole-magnitude.svg) | ![Phase decreases from zero to minus ninety degrees, with transition slope minus forty-five degrees per decade.](figs/bode-summary-lhp-pole-phase.svg) |
| **LHP zero**, $(s+a)/a$ | ![Magnitude starts at zero decibels, then rises at twenty decibels per decade toward plus infinity.](figs/bode-summary-lhp-zero-magnitude.svg) | ![Phase increases from zero to ninety degrees, with transition slope forty-five degrees per decade.](figs/bode-summary-lhp-zero-phase.svg) |
| **Pure integrator**, $1/s$ | ![Magnitude falls from plus infinity to minus infinity at twenty decibels per decade.](figs/bode-summary-integrator-magnitude.svg) | ![Constant phase of minus ninety degrees, with zero slope.](figs/bode-summary-integrator-phase.svg) |
| **Pure differentiator**, $s$ | ![Magnitude rises from minus infinity to plus infinity at twenty decibels per decade.](figs/bode-summary-differentiator-magnitude.svg) | ![Constant phase of ninety degrees, with zero slope.](figs/bode-summary-differentiator-phase.svg) |
| **Negative gain**, $-K$ | ![Constant magnitude of 20 log base ten K decibels, with zero slope.](figs/bode-summary-negative-gain-magnitude.svg) | ![Constant phase of minus one hundred eighty degrees, with zero slope.](figs/bode-summary-negative-gain-phase.svg) |
| **RHP pole**, $a/(s-a)$ | ![Magnitude starts at zero decibels, then falls at twenty decibels per decade toward minus infinity.](figs/bode-summary-rhp-pole-magnitude.svg) | ![Phase increases from minus one hundred eighty to minus ninety degrees, with transition slope forty-five degrees per decade.](figs/bode-summary-rhp-pole-phase.svg) |
| **RHP zero**, $(s-a)/a$ | ![Magnitude starts at zero decibels, then rises at twenty decibels per decade toward plus infinity.](figs/bode-summary-rhp-zero-magnitude.svg) | ![Phase decreases from one hundred eighty to ninety degrees, with transition slope minus forty-five degrees per decade.](figs/bode-summary-rhp-zero-phase.svg) |
| **Second-order poles**, $1/Q(s)$ | ![Magnitude starts at zero decibels, then falls at forty decibels per decade toward minus infinity.](figs/bode-summary-second-order-poles-magnitude.svg) | ![Phase decreases from zero to minus one hundred eighty degrees, with rough transition slope minus ninety degrees per decade.](figs/bode-summary-second-order-poles-phase.svg) |
| **Second-order zeros**, $Q(s)$ | ![Magnitude starts at zero decibels, then rises at forty decibels per decade toward plus infinity.](figs/bode-summary-second-order-zeros-magnitude.svg) | ![Phase increases from zero to one hundred eighty degrees, with rough transition slope ninety degrees per decade.](figs/bode-summary-second-order-zeros-phase.svg) |

## Putting the building blocks together

We can now turn the addition rules from the beginning of the chapter into a practical sketching procedure. The goal is to keep track of three things: **where the plots start, how each block changes them, and where they must end**. A sketch that passes these checks is much easier to trust than one assembled by remembering the shape of each block alone.

### A sketching checklist

1. **Factor and normalize the transfer function.** Identify the gain, poles and zeros at the origin, nonzero real poles and zeros, and second-order pairs. Extract constants carefully: for example, $s+a=a(1+s/a)$, so normalizing a factor changes the gain outside the product. Keep track of negative signs and right-half-plane roots. Simplify any common numerator and denominator factors before counting the blocks.

2. **List the corner frequencies in increasing order.** A real root at $\pm a$ has corner frequency $a$; a second-order pair has corner frequency $\omega_n$. Roots at the origin contribute from the start and have no positive corner to list. For the combined plot, use a **common frequency axis**, usually $\omega$ in rad/s. A value $r=1$ refers to a different physical frequency for blocks with different corners, so we cannot add their normalized plots at the same $r$.

3. **Choose a positive starting and ending frequency.** A useful first choice is to start one decade below the lowest nonzero corner and end one decade above the highest. This includes the usual phase-transition intervals. Extend the range if the exact response has not approached its limiting behavior closely enough. Starting two decades below the first corner often makes the initial phase easier to identify. If every pole and zero is at the origin, choose a positive frequency range appropriate to the application; there is no nonzero corner to set the range.

4. **Calculate the starting magnitude and phase.** Add the contributions of all blocks at the chosen starting frequency. Use their low-frequency limits for an initial estimate, then evaluate $G(i\omega_{\mathrm{start}})$ if needed. A positive gain contributes $20\log_{10}K$ dB and $0^\circ$; a negative gain has the same magnitude but contributes a $180^\circ$ phase offset. Each integrator contributes a $-20$ dB-per-decade slope and $-90^\circ$ from the start; each differentiator contributes the opposite. Thus, the plot need not start at $0$ dB, at $0^\circ$, or with a horizontal magnitude line. The starting frequency chooses the visible window; it does not let us choose the starting height arbitrarily.

5. **Update the magnitude slope at every corner.** A first-order zero adds $20$ dB per decade and a first-order pole subtracts $20$; a second-order zero pair adds $40$ and a pole pair subtracts $40$. Repeated roots count repeatedly. Right- and left-half-plane roots produce the same magnitude-slope changes. Continue each segment from the height reached by the previous segment, rather than restarting at $0$ dB.

6. **Add the phase contributions at each frequency.** Mark the transition intervals, including those that overlap, and add their vertical values. Use each block's phase direction and starting phase; magnitude slopes alone do not determine these. Keep a continuous phase branch, allowing the total to pass below $-180^\circ$ or above $180^\circ$. For second-order blocks, use damping to judge whether the phase transition should be sharper than the rough straight-line convention.

7. **Check the corners and the high-frequency limits.** First-order magnitude asymptotes miss the exact value by about $3$ dB at their own corner, while lightly damped second-order blocks can produce much larger peaks or dips. Evaluate a few exact points near important corners. Finally, check the ending magnitude slope and phase against the transfer function's overall pole and zero counts, signs, and locations, as described below.

### Checking the two ends of the sketch

At low frequency, normalized nonzero LHP factors approach one. If the remaining low-frequency expression is $G(i\omega)\approx K_0(i\omega)^q$, then $q$ is the number of zeros at the origin minus the number of poles at the origin. The starting magnitude slope is $20q$ dB per decade, and the limiting phase is $\angle K_0+90^\circ q$. Include any signs from RHP factors in $K_0$. When $q\ne0$, this coefficient is not a finite, nonzero static gain; use the chosen positive starting frequency to find a magnitude value.

At high frequency, let $N_z$ and $N_p$ be the total numbers of finite zeros and poles, **including multiplicity and roots at the origin**. A second-order pair counts as two. The ending magnitude slope must be

```{math}
S_{\mathrm{high}}=20(N_z-N_p)\quad\text{dB per decade}.
```

For example, three poles and one zero require a final slope of $-40$ dB per decade. A flat ending slope requires equal numerator and denominator degrees, although its height still depends on the gain.

The phase check also requires signs and root locations. If all nonzero roots are in the LHP and the normalized overall gain is positive, the continuous phase tends to $90^\circ(N_z-N_p)$. A negative gain adds its chosen $180^\circ$ offset, while RHP roots change the phase contributions even though their magnitude slopes are unchanged. More generally, if the ratio of the leading polynomial coefficients is $\kappa$, then

```{math}
G(i\omega)\approx\kappa(i\omega)^{N_z-N_p},
\qquad
\phi_{\mathrm{high}}\equiv\angle\kappa
+90^\circ(N_z-N_p)\pmod{360^\circ}.
```

This last check determines the angle modulo $360^\circ$. Add the individual block phases to determine which continuous branch the sketch follows. For example, an ending phase of $-270^\circ$ and one of $90^\circ$ represent the same complex direction, but only one may continue smoothly from the chosen starting phase.

### Worked examples

The following figures show the individual **sketched** contributions, their sum, and the exact combined response. All contributions in a figure are evaluated on the same physical frequency axis. Differences between the exact curve and the summed sketch show where the building-block approximations matter.

Each example also includes magnitude- and phase-slope tables, with frequency decades as columns and building blocks as rows. All column boundaries are in rad/s; the first or last column is shortened when the plotted range ends partway through a decade. Entries are **slopes of the straight-line sketches**, in dB/decade or degrees/decade, rather than magnitude or phase values. Add the block entries vertically to obtain the total slope.

A slope can change inside a decade. For example, $0\xrightarrow{2}+20$ means a slope of zero below $2$ rad/s and $+20$ above it, within that column. Multiple arrows indicate successive changes at the frequencies written above them. A zero phase slope means a constant phase, which need not be $0^\circ$: the integrator's phase remains $-90^\circ$, and the negative gain's phase remains $-180^\circ$. The second-order phase slopes use the rough two-decade transition described earlier.

::::{admonition} Example: Normalizing the gain and tracking the slopes
:class: example
:name: ch8-example-combined-real-factors

Sketch

```{math}
G(s)=\frac{100(s+2)}{(s+10)(s+100)}
=0.2\,\frac{1+s/2}{(1+s/10)(1+s/100)}.
```

**Blocks and starting point.** The normalized gain is $0.2$, rather than $100$. There is an LHP zero at $-2$ and LHP poles at $-10$ and $-100$, giving corners at $2$, $10$, and $100$ rad/s. Choose $0.02\leq\omega\leq10^4$ rad/s. Well below the first corner, $G(i\omega)\approx0.2$, so the magnitude starts near $20\log_{10}(0.2)=-13.98$ dB, the phase near $0^\circ$, and the magnitude slope at zero.

**Magnitude.** Start with zero slope below $2$ rad/s. The zero adds $20$ dB per decade at $2$ rad/s; the poles each subtract $20$ at $10$ and $100$ rad/s. The tables below show each block's contribution across the plotted decades.

The magnitude sketch reaches $-13.98+20\log_{10}(10/2)=0$ dB at $10$ rad/s, stays at $0$ dB until $100$ rad/s, then falls. These are sketch values; the exact curve is rounded near the corners.

**Phase.** The exact phase is

```{math}
\phi(\omega)=\tan^{-1}(\omega/2)
-\tan^{-1}(\omega/10)-\tan^{-1}(\omega/100).
```

For the sketch, the zero's transition spans $0.2$ to $20$ rad/s, while the two pole transitions span $1$ to $100$ and $10$ to $1000$ rad/s. The intervals overlap, so add their contributions instead of finishing one transition before starting the next. The zero initially raises the phase; the poles eventually bring it down.

**Ending check.** One zero and two poles give a final slope of $-20$ dB per decade and phase of $-90^\circ$. Directly, $G(i\omega)\approx100/(i\omega)$, which confirms both limits and the height of the high-frequency asymptote.

**Magnitude slopes (dB/decade)**

| Building block | $0.02$–$0.1$ | $0.1$–$1$ | $1$–$10$ | $10$–$100$ | $100$–$10^3$ | $10^3$–$10^4$ |
| --- | --- | --- | --- | --- | --- | --- |
| Gain $0.2$ | $0$ | $0$ | $0$ | $0$ | $0$ | $0$ |
| Zero at $-2$ | $0$ | $0$ | $0\xrightarrow{2}+20$ | $+20$ | $+20$ | $+20$ |
| Pole at $-10$ | $0$ | $0$ | $0$ | $-20$ | $-20$ | $-20$ |
| Pole at $-100$ | $0$ | $0$ | $0$ | $0$ | $-20$ | $-20$ |
| **Total** | $0$ | $0$ | $0\xrightarrow{2}+20$ | $0$ | $-20$ | $-20$ |

**Phase slopes (degrees/decade)**

| Building block | $0.02$–$0.1$ | $0.1$–$1$ | $1$–$10$ | $10$–$100$ | $100$–$10^3$ | $10^3$–$10^4$ |
| --- | --- | --- | --- | --- | --- | --- |
| Gain $0.2$ | $0$ | $0$ | $0$ | $0$ | $0$ | $0$ |
| Zero at $-2$ | $0$ | $0\xrightarrow{0.2}+45$ | $+45$ | $+45\xrightarrow{20}0$ | $0$ | $0$ |
| Pole at $-10$ | $0$ | $0$ | $-45$ | $-45$ | $0$ | $0$ |
| Pole at $-100$ | $0$ | $0$ | $0$ | $-45$ | $-45$ | $0$ |
| **Total** | $0$ | $0\xrightarrow{0.2}+45$ | $0$ | $-45\xrightarrow{20}-90$ | $-45$ | $0$ |

```{figure} figs/bode-combined-real-factors.svg
:name: fig-ch8-combined-real-factors
:alt: Bode construction for a gain, one left-half-plane zero, and two left-half-plane poles. The magnitude sketch has slopes zero, plus twenty, zero, and minus twenty decibels per decade. The phase initially rises and ultimately tends to minus ninety degrees.
:width: 100%
:align: center

Combining a gain, one zero, and two poles. Thin dotted curves are individual sketches; their sum is dashed orange, and the exact combined response is solid blue.
```

::::

::::{admonition} Example: Starting with an integrator
:class: example
:name: ch8-example-combined-integrator

Consider

```{math}
G(s)=\frac{100(s+10)}{s(s+100)}
=10\,\frac{1+s/10}{s(1+s/100)}.
```

**Blocks and starting point.** There is a gain of $10$, an integrator, an LHP zero with corner $10$ rad/s, and an LHP pole with corner $100$ rad/s. Choose $0.1\leq\omega\leq10^4$ rad/s. Below the nonzero corners,

```{math}
G(i\omega)\approx\frac{10}{i\omega}.
```

At $\omega_{\mathrm{start}}=0.1$ rad/s, the magnitude is therefore approximately $100$, or $40$ dB, and the phase is approximately $-90^\circ$. There is no finite static gain to use as a horizontal starting level.

**Magnitude.** The integrator gives an initial slope of $-20$ dB per decade. Starting at $40$ dB at $0.1$ rad/s, the sketch falls to $0$ dB at $10$ rad/s. The zero then changes the total slope to zero. At $100$ rad/s, the remaining pole restores a slope of $-20$ dB per decade.

**Phase.** Add the zero and pole transitions to the integrator's constant $-90^\circ$:

```{math}
\phi(\omega)=-90^\circ
+\tan^{-1}(\omega/10)-\tan^{-1}(\omega/100),
```

where the inverse tangents are expressed in degrees. The phase rises above $-90^\circ$ over the middle frequencies, then returns toward $-90^\circ$ as the pole's contribution catches up.

**Ending check.** Count the pole at the origin: there are two poles and one zero. The final slope is $-20$ dB per decade, and the final phase is $-90^\circ$. The approximation $G(i\omega)\approx100/(i\omega)$ confirms these limits. The starting and ending slopes happen to match, even though the magnitude is flat between the two nonzero corners.

**Magnitude slopes (dB/decade)**

| Building block | $0.1$–$1$ | $1$–$10$ | $10$–$100$ | $100$–$10^3$ | $10^3$–$10^4$ |
| --- | --- | --- | --- | --- | --- |
| Gain $10$ | $0$ | $0$ | $0$ | $0$ | $0$ |
| Integrator $1/s$ | $-20$ | $-20$ | $-20$ | $-20$ | $-20$ |
| Zero at $-10$ | $0$ | $0$ | $+20$ | $+20$ | $+20$ |
| Pole at $-100$ | $0$ | $0$ | $0$ | $-20$ | $-20$ |
| **Total** | $-20$ | $-20$ | $0$ | $-20$ | $-20$ |

**Phase slopes (degrees/decade)**

| Building block | $0.1$–$1$ | $1$–$10$ | $10$–$100$ | $100$–$10^3$ | $10^3$–$10^4$ |
| --- | --- | --- | --- | --- | --- |
| Gain $10$ | $0$ | $0$ | $0$ | $0$ | $0$ |
| Integrator $1/s$ | $0$ | $0$ | $0$ | $0$ | $0$ |
| Zero at $-10$ | $0$ | $+45$ | $+45$ | $0$ | $0$ |
| Pole at $-100$ | $0$ | $0$ | $-45$ | $-45$ | $0$ |
| **Total** | $0$ | $+45$ | $0$ | $-45$ | $0$ |

```{figure} figs/bode-combined-integrator.svg
:name: fig-ch8-combined-integrator
:alt: Bode construction with an integrator, gain, zero, and pole. The magnitude starts at forty decibels at 0.1 radians per second with a falling slope, becomes flat between ten and one hundred radians per second, then falls again. Phase starts and ends near minus ninety degrees.
:width: 100%
:align: center

An integrator sets the initial slope and phase. The gain and chosen starting frequency together determine the starting magnitude.
```

::::

::::{admonition} Example: Including a lightly damped pole pair
:class: example
:name: ch8-example-combined-second-order

Sketch

```{math}
G(s)=\frac{5(s+20)}{s^2+2s+25}
=4\,\frac{1+s/20}{(s/5)^2+0.4(s/5)+1}.
```

**Blocks and starting point.** The gain is $4$, the second-order pole pair has $\omega_n=5$ rad/s and $\zeta=0.2$, and the LHP zero has corner $20$ rad/s. Choose $0.05\leq\omega\leq2000$ rad/s. The low-frequency magnitude is approximately $20\log_{10}4=12.04$ dB, with phase near $0^\circ$.

**Magnitude.** Start horizontally at $12.04$ dB. At $5$ rad/s, the pole pair changes the slope to $-40$ dB per decade. At $20$ rad/s, the zero changes it to $-20$. The sketch reaches $12.04-40\log_{10}(20/5)=-12.04$ dB at $20$ rad/s.

**Check near the pole pair.** Because damping is small, the straight-line sketch misses a substantial peak near $5$ rad/s. At the natural frequency, the pole block contributes magnitude $1/(2\zeta)=2.5$, while the zero contributes $\sqrt{1+(5/20)^2}$. Thus,

```{math}
|G(5i)|=4(2.5)\sqrt{1+(5/20)^2}\approx10.31,
```

or approximately $20.26$ dB. Marking this point gives a much better picture than joining the asymptotes alone. It is a check at $\omega_n$, not a calculation of the exact peak location of the combined system.

**Phase.** Add the pole pair's $0^\circ$ to $-180^\circ$ transition to the zero's $0^\circ$ to $90^\circ$ transition. At $5$ rad/s, their sum is $-90^\circ+\tan^{-1}(5/20)\approx-75.96^\circ$. The lightly damped pair makes the exact drop much sharper than the rough phase sketch.

**Ending check.** The pair counts as two poles. With one zero, the final slope is $-20$ dB per decade and the final phase is $-90^\circ$. The leading terms give $G(i\omega)\approx5/(i\omega)$, consistent with the high-frequency magnitude line.

**Magnitude slopes (dB/decade)**

| Building block | $0.05$–$0.1$ | $0.1$–$1$ | $1$–$10$ | $10$–$100$ | $100$–$10^3$ | $10^3$–$2000$ |
| --- | --- | --- | --- | --- | --- | --- |
| Gain $4$ | $0$ | $0$ | $0$ | $0$ | $0$ | $0$ |
| Pole pair, $\omega_n=5$ | $0$ | $0$ | $0\xrightarrow{5}-40$ | $-40$ | $-40$ | $-40$ |
| Zero at $-20$ | $0$ | $0$ | $0$ | $0\xrightarrow{20}+20$ | $+20$ | $+20$ |
| **Total** | $0$ | $0$ | $0\xrightarrow{5}-40$ | $-40\xrightarrow{20}-20$ | $-20$ | $-20$ |

**Phase slopes (degrees/decade)**

| Building block | $0.05$–$0.1$ | $0.1$–$1$ | $1$–$10$ | $10$–$100$ | $100$–$10^3$ | $10^3$–$2000$ |
| --- | --- | --- | --- | --- | --- | --- |
| Gain $4$ | $0$ | $0$ | $0$ | $0$ | $0$ | $0$ |
| Pole pair, $\omega_n=5$ | $0$ | $0\xrightarrow{0.5}-90$ | $-90$ | $-90\xrightarrow{50}0$ | $0$ | $0$ |
| Zero at $-20$ | $0$ | $0$ | $0\xrightarrow{2}+45$ | $+45$ | $+45\xrightarrow{200}0$ | $0$ |
| **Total** | $0$ | $0\xrightarrow{0.5}-90$ | $-90\xrightarrow{2}-45$ | $-45\xrightarrow{50}+45$ | $+45\xrightarrow{200}0$ | $0$ |

```{figure} figs/bode-combined-second-order.svg
:name: fig-ch8-combined-second-order
:alt: A gain, lightly damped pole pair, and zero combine into a Bode response with a peak near five radians per second. The straight-line magnitude sketch misses the peak. The final magnitude slope is minus twenty decibels per decade and phase tends to minus ninety degrees.
:width: 100%
:align: center

A second-order pair contributes two poles, while its damping determines the correction near the corner. The exact curve reveals the peak that the basic magnitude sketch misses.
```

::::

::::{admonition} Example: A right-half-plane zero and the phase check
:class: example
:name: ch8-example-combined-rhp-zero

Consider

```{math}
\begin{aligned}
G(s)&=\frac{-250(s-2)}{(s+5)(s+20)}\\
&=5\,\frac{1-s/2}{(1+s/5)(1+s/20)}\\
&=(-5)\,\frac{(s-2)/2}{(1+s/5)(1+s/20)}.
\end{aligned}
```

**Blocks and starting point.** The final form uses the RHP-zero block introduced earlier and a negative gain. Their low-frequency phases are $180^\circ$ and $-180^\circ$, which cancel. Thus, despite the negative gain in this factorization, the complete transfer function starts with magnitude approximately $5$, or $13.98$ dB, and phase approximately $0^\circ$. Choose $0.02\leq\omega\leq2000$ rad/s.

**Magnitude.** The zero at $+2$ has the same magnitude contribution as a zero at $-2$. The two LHP poles have corners $5$ and $20$ rad/s. Starting from a flat magnitude, the total slopes are $20$ dB per decade from $2$ to $5$, zero from $5$ to $20$, and $-20$ above $20$ rad/s. The sketch reaches $13.98+20\log_{10}(5/2)=21.94$ dB at $5$ rad/s and remains there until $20$ rad/s.

**Phase.** The factor $1-s/2$ has phase $-\tan^{-1}(\omega/2)$: equivalently, add the negative gain's $-180^\circ$ to the RHP-zero block's $180^\circ-\tan^{-1}(\omega/2)$. Including the two poles gives

```{math}
\phi(\omega)=-\tan^{-1}(\omega/2)
-\tan^{-1}(\omega/5)-\tan^{-1}(\omega/20).
```

All three phase transitions decrease the total. The phase therefore tends to $-270^\circ$, rather than the $-90^\circ$ that an LHP zero with these two poles would produce. Their magnitude plots would be identical.

**Ending check.** One zero and two poles still require a final magnitude slope of $-20$ dB per decade. However, the leading terms now give $G(i\omega)\approx-250/(i\omega)$, whose angle is $90^\circ$ modulo $360^\circ$. This agrees with the continuous phase ending at $-270^\circ$. Pole and zero counts check the magnitude slope; their signs and locations are essential for checking the phase branch.

**Magnitude slopes (dB/decade)**

| Building block | $0.02$–$0.1$ | $0.1$–$1$ | $1$–$10$ | $10$–$100$ | $100$–$10^3$ | $10^3$–$2000$ |
| --- | --- | --- | --- | --- | --- | --- |
| Gain $-5$ | $0$ | $0$ | $0$ | $0$ | $0$ | $0$ |
| RHP zero $(s-2)/2$ | $0$ | $0$ | $0\xrightarrow{2}+20$ | $+20$ | $+20$ | $+20$ |
| Pole at $-5$ | $0$ | $0$ | $0\xrightarrow{5}-20$ | $-20$ | $-20$ | $-20$ |
| Pole at $-20$ | $0$ | $0$ | $0$ | $0\xrightarrow{20}-20$ | $-20$ | $-20$ |
| **Total** | $0$ | $0$ | $0\xrightarrow{2}+20\xrightarrow{5}0$ | $0\xrightarrow{20}-20$ | $-20$ | $-20$ |

**Phase slopes (degrees/decade)**

| Building block | $0.02$–$0.1$ | $0.1$–$1$ | $1$–$10$ | $10$–$100$ | $100$–$10^3$ | $10^3$–$2000$ |
| --- | --- | --- | --- | --- | --- | --- |
| Gain $-5$ | $0$ | $0$ | $0$ | $0$ | $0$ | $0$ |
| RHP zero $(s-2)/2$ | $0$ | $0\xrightarrow{0.2}-45$ | $-45$ | $-45\xrightarrow{20}0$ | $0$ | $0$ |
| Pole at $-5$ | $0$ | $0\xrightarrow{0.5}-45$ | $-45$ | $-45\xrightarrow{50}0$ | $0$ | $0$ |
| Pole at $-20$ | $0$ | $0$ | $0\xrightarrow{2}-45$ | $-45$ | $-45\xrightarrow{200}0$ | $0$ |
| **Total** | $0$ | $0\xrightarrow{0.2}-45\xrightarrow{0.5}-90$ | $-90\xrightarrow{2}-135$ | $-135\xrightarrow{20}-90\xrightarrow{50}-45$ | $-45\xrightarrow{200}0$ | $0$ |

```{figure} figs/bode-combined-rhp-zero.svg
:name: fig-ch8-combined-rhp-zero
:alt: A right-half-plane zero, negative gain, and two left-half-plane poles have low-frequency phase zero but high-frequency continuous phase minus two hundred seventy degrees. The magnitude slopes are the same as for a corresponding left-half-plane zero.
:width: 100%
:align: center

A RHP zero changes the phase direction without changing its magnitude contribution. Adding the block phases continuously avoids an incorrect high-frequency phase check.
```

::::

## Knowledge check

```{exercise} Knowledge check
:label: ch8-knowledge-check

1. Why do we use decibels for the magnitude plot and a logarithmic frequency axis? When we combine building blocks, which addition rules are exact and which parts of the sketch are approximations?
2. Normalize $G(s)=50(s+4)/[(s+2)(s+20)]$. What is the overall gain, and what are the corner frequencies? What low-frequency magnitude and phase should the sketch approach?
3. How would you choose a starting and ending frequency for a system with corners at $2$, $10$, and $100$ rad/s? Does choosing the starting frequency also let you choose the starting magnitude?
4. For $G(s)=10/s$, find the magnitude in decibels and phase at $\omega=0.1$ rad/s. What are the magnitude slope and phase slope? Why is there no corner at a positive frequency?
5. For an LHP pole with corner $a$, over which interval do we sketch the phase transition? What is its slope in degrees per decade? How do these answers change for an LHP zero?
6. The blocks $a/(s+a)$ and $a/(s-a)$ have the same magnitude at every positive frequency. Do they have the same phase? State the low- and high-frequency phase limits using the conventions in this chapter.
7. For the normalized second-order pole block with $\zeta=0.1$, what are its magnitude and phase at $\omega=\omega_n$? What is its high-frequency magnitude slope? Why does the basic magnitude sketch need a correction near the corner?
8. A transfer function has four poles and one zero, counting multiplicity and roots at the origin. What final magnitude slope must its Bode plot have? What additional information is needed to check the final phase and its continuous branch?
9. For the LHP-pole block $G(i\omega)=1/(1+ir)$, where is the point in the complex plane at $r=1$? As $r$ increases, which way does the vector from the origin rotate, and what phase does it approach?
10. Can we evaluate $G(i\omega)$ and sketch Bode plots for a system with a RHP pole? Do those plots guarantee that a sinusoidal input produces an attracting sinusoidal steady-state response?
```

:::{admonition} Solutions: Knowledge check
:class: dropdown

1. **Decibels turn magnitude products into sums; the logarithmic axis displays frequency ratios and makes power-law asymptotes straight.** Adding block magnitudes in decibels and adding their phases are exact operations, with angles understood modulo $360^\circ$. Approximating each block by magnitude asymptotes and straight-line phase transitions introduces the sketching error.

2. **$G(s)=5(1+s/4)/[(1+s/2)(1+s/20)]$.** The gain is $5$, and the corners are $2$, $4$, and $20$ rad/s. The low-frequency magnitude tends to $20\log_{10}5\approx13.98$ dB and the phase to $0^\circ$.

3. **A reasonable first range is $0.2$ to $1000$ rad/s.** Starting at $0.02$ rad/s instead gives more room to see the low-frequency limit. The transfer function fixes the starting magnitude and phase; changing the range only changes which part of the curves is visible.

4. **The magnitude is $100$, or $40$ dB, and the phase is $-90^\circ$.** The magnitude slope is $-20$ dB per decade, while the phase slope is zero because the phase is constant. The pole is at the origin, which lies infinitely far to the left on a logarithmic frequency axis.

5. **The transition spans $a/10$ to $10a$, with slope $-45^\circ$ per decade for the pole.** It connects $0^\circ$ to $-90^\circ$. The LHP zero uses the same interval but slope $+45^\circ$ per decade, connecting $0^\circ$ to $90^\circ$.

6. **Their phase limits differ.** The LHP pole goes from $0^\circ$ to $-90^\circ$; the RHP pole $a/(s-a)$ goes from $-180^\circ$ to $-90^\circ$. These limits depend on the sign in the chosen normalized factor, so keep any extracted negative gain when comparing representations.

7. **$|G(i\omega_n)|=1/(2\zeta)=5$, or approximately $13.98$ dB, and the phase is $-90^\circ$.** The final magnitude slope is $-40$ dB per decade because the block contains two poles. Small damping produces a resonant peak near the corner that the two straight magnitude asymptotes omit; the peak is not exactly at $\omega_n$ for positive damping.

8. **The final magnitude slope is $20(1-4)=-60$ dB per decade.** Check the gain's sign and whether the roots lie in the LHP or RHP, then add the block phases continuously. If all nonzero roots are in the LHP and the normalized gain is positive, the continuous phase tends to $-270^\circ$. The leading-coefficient check determines the limiting angle only modulo $360^\circ$.

9. **At $r=1$, $G(i\omega)=(1-i)/2$, so the point is $(1/2,-1/2)$ and its phase is $-45^\circ$.** The vector rotates clockwise as $r$ increases, with its phase approaching $-90^\circ$. Although the point approaches the origin, its limiting direction determines the limiting phase; the angle at the origin itself is undefined.

10. **Yes, wherever $G(i\omega)$ is finite, but an attracting sinusoidal steady state is not guaranteed.** A RHP pole allows growing natural-response terms. The algebraic frequency response describes a sinusoidal particular response, while the complete response can grow instead of approaching it.
:::

## Problems

### Complex-plane sketches of building blocks

```{problem} Paths of the individual building blocks
:label: ch8-problem-building-block-paths

Sketch the path of $G(i\omega)$ for each of the **ten individual building blocks** in the building-block summary. Use $K=2$, $a=3$ rad/s, and, for the second-order blocks, $\omega_n=5$ rad/s and $\zeta=0.2$.

1. Plot $\operatorname{Re}G(i\omega)$ horizontally and $\operatorname{Im}G(i\omega)$ vertically. These axes describe the value of the frequency response, rather than pole and zero locations in the $s$-plane. Include only positive $\omega$.
2. For each block with a nonzero corner, calculate points at $r=0.1$, $1$, and $10$, where $r=\omega/\omega_c$. Label the corresponding frequencies and identify the limits as $\omega\to0^+$ and $\omega\to\infty$.
3. For the integrator and differentiator, use $\omega=0.1$, $1$, and $10$ rad/s instead. For the constant gains, explain why all frequency values give the same point.
4. For blocks whose points move, connect them with a smooth schematic path and add arrows for increasing $\omega$. If a path approaches the origin or becomes unbounded, indicate its limiting direction. Draw vectors from the origin to selected points and explain how their rotation, or absence of rotation, verifies the block's phase behavior.
```

### Bode plot practice

For **every transfer function** in the problems below, complete the following steps before answering its additional questions. Take frequencies in rad/s. Use the building-block sketches to construct the Bode plots of the complete transfer function.

1. Write the transfer function in normalized building-block form. Identify its gain, poles, zeros, and nonzero corner frequencies. For a second-order block, identify $\omega_n$ and $\zeta$.
2. Choose a positive frequency range. Determine the starting magnitude and phase, then make tables of each block's contribution to the magnitude and phase slopes, including the total slopes.
3. Sketch the Bode magnitude and continuous phase plots by hand. Mark the corners and check the final magnitude slope and phase. Where appropriate, indicate a damping-dependent peak or dip and calculate a representative exact value near it.

```{problem} First-order factors and a sign change
:label: ch8-problem-first-order-paths

Consider

$$
G_1(s)=\frac{12}{s+3},
\qquad
G_2(s)=\frac{2(s+3)}{s+12},
\qquad
G_3(s)=\frac{-12}{s+3}.
$$

1. For $G_1$, calculate the exact magnitude and phase at $\omega=3$ rad/s and compare them with the low-frequency limits and the values on your sketches.
2. For $G_2$, compare its low- and high-frequency gains. Use the order of the zero and pole corners to explain the phase increase and subsequent return toward $0^\circ$.
3. Compare $G_1$ and $G_3$. Describe how multiplication by $-1$ changes the magnitude and continuous phase plots. Use a phase branch starting at $-180^\circ$ for $G_3$.
```

```{problem} A zero between two poles
:label: ch8-problem-zero-between-poles

Consider

$$
G(s)=\frac{40(s+5)}{(s+1)(s+20)}.
$$

1. Explain why the normalized gain differs from the coefficient $40$ in the unnormalized expression.
2. Identify the frequency intervals over which the magnitude sketch is flat, falling, or rising. Account for the overlapping phase transitions.
3. Calculate the exact magnitude and phase at $\omega=1$, $5$, and $20$ rad/s. Mark these values on the Bode plots and compare them with the straight-line sketches.
```

```{problem} An integrator and a differentiating factor
:label: ch8-problem-origin-paths

Consider

$$
G_1(s)=\frac{30}{s(s+6)},
\qquad
G_2(s)=\frac{3s}{s+6}.
$$

1. Start both Bode plots at $\omega=0.06$ rad/s. Calculate the starting magnitude and phase estimates and explain why neither plot starts with a horizontal magnitude asymptote.
2. Explain why the origin is absent from the logarithmic frequency axis even though the pole or zero there affects the entire sketch.
3. For each transfer function, find the low- and high-frequency limits of the magnitude and phase. Calculate their exact values at $\omega=6$ rad/s and compare them with your sketches.
```

```{problem} Repeated poles and zeros
:label: ch8-problem-repeated-factors

Consider

$$
G(s)=\frac{8(s+4)^2}{(s+1)(s+16)^2}.
$$

1. Treat the repeated zero and repeated pole as repeated first-order blocks. What are their magnitude-slope changes and phase-transition slopes?
2. Count all poles and zeros with multiplicity and use the count to check the high-frequency behavior.
3. Calculate the exact phase at $\omega=1$, $4$, and $16$ rad/s and mark these values on the phase plot. Does the phase change in only one direction throughout the frequency range? If needed, evaluate additional frequencies between the corners to check the shape of your phase sketch.
```

```{problem} Damping and a second-order pole pair
:label: ch8-problem-damped-pole-pair

Consider the family

$$
G_\zeta(s)=\frac{100}{s^2+20\zeta s+100},
\qquad \zeta\in\{0.2,\,0.8,\,1\}.
$$

1. Sketch the three Bode responses on common axes. Which asymptotes and phase limits are shared, and which features depend on damping?
2. Calculate the exact magnitude and phase at $\omega=10$ rad/s for each damping ratio and mark these values on the Bode plots. Which value is independent of damping?
3. Which responses have a resonant peak above the low-frequency magnitude? For those that do, calculate its frequency and explain why it differs from the corner frequency.
4. Compare the Bode plots near the corner. How does smaller damping change the maximum magnitude and the sharpness of the phase transition?
```

```{problem} A second-order zero pair
:label: ch8-problem-second-order-zeros

Consider

$$
G(s)=\frac{s^2+2s+25}{(s+1)(s+20)}.
$$

1. Identify the natural frequency and damping ratio of the zero pair. Sketch its magnitude dip as a correction to the combined straight-line asymptotes.
2. Find the low- and high-frequency gains. Explain why the final magnitude slope is zero without requiring the two endpoint magnitudes to be equal.
3. Calculate the exact magnitude and phase at $\omega=1$, $5$, and $20$ rad/s. Mark these values on the Bode plots and use them to refine the sketches near the corners.
4. Does the magnitude minimum of the complete transfer function necessarily occur at the minimum of its isolated zero block? Explain how the other factors affect the combined response.
```

```{problem} Moving a zero into the right half-plane
:label: ch8-problem-rhp-zero-comparison

Compare

$$
G_L(s)=\frac{6(s+2)}{(s+4)(s+12)},
\qquad
G_R(s)=\frac{-6(s-2)}{(s+4)(s+12)}.
$$

1. Show that the two transfer functions have the same low-frequency gain and the same magnitude at every frequency.
2. Use normalized factors, including any necessary negative gain, to determine their continuous phase curves starting near $0^\circ$. Compare the limiting phases and explain why pole and zero counts alone do not distinguish them.
3. Calculate the exact phase of each transfer function at $\omega=2$, $4$, and $12$ rad/s and mark the results on their phase plots. Explain how the phase curves differ despite their identical magnitude curves.
4. Does moving the zero into the RHP make either system BIBO unstable? Justify your answer using the pole locations.
```

```{problem} A right-half-plane pole
:label: ch8-problem-rhp-pole-path

Consider

$$
G(s)=\frac{4}{(s-2)(s+8)}.
$$

1. Normalize the transfer function using the RHP-pole convention in this chapter. Check the gain's sign and the starting phase carefully; use a continuous phase branch starting at $-180^\circ$.
2. Determine whether the phase changes monotonically, and check its high-frequency limit against the leading terms of the transfer function.
3. Calculate the exact magnitude and phase at $\omega=2$ and $8$ rad/s. Mark these values on the Bode plots and compare them with your sketches.
4. Is the system BIBO stable? Explain what its Bode plot tells us about a sinusoidal particular response, and why the complete response need not approach it.
```
