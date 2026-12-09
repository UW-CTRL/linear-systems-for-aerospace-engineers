# Frequency response

```{note}
Before starting this chapter, refresh your knowledge of complex numbers, particularly Euler's formula, real and imaginary parts, complex conjugates, and magnitude and phase in polar form. These ideas are central to the frequency-response derivation. See the [Complex Numbers appendix](a03-complex-numbers.md) for a review.
```

In the preceding chapters, we used transfer functions to predict responses to impulses and steps, and derived models for mechanical systems such as a car suspension. These inputs reveal how a system reacts to a sudden event or a change in operating conditions. Many engineering systems also experience forces or support motions that repeat: an engine turns, a rotor spins, or a vehicle travels over a regularly spaced road surface. How does a system respond when the excitation continues to oscillate?

This chapter develops the **frequency response** of an LTI system. We first examine why oscillatory inputs matter, then describe them using sinusoids and superposition. Finally, we derive how the transfer function determines the amplitude and phase of the sinusoidal steady-state output. Representing and sketching that frequency response with Bode plots is the subject of a separate chapter.

## Why study oscillatory inputs?

An oscillatory input repeatedly changes in time, often reversing direction about a reference value. In a mechanical system, this can produce **vibration**: motion about an equilibrium configuration. The input might be an applied force, a torque, or the displacement of a support. Which quantity counts as the input depends on the model and the engineering question.

| Engineering system | Possible input | Response of interest |
| :--- | :--- | :--- |
| A rotating engine or rotor with an imbalance | A periodic force transmitted through its mounts | Motion of the supported structure or force transmitted to the surrounding structure |
| A helicopter rotor | Periodic loads associated with blade passage | Motion of the airframe or equipment attached to it |
| A car traveling over a repeating road profile | Vertical road displacement at the wheel | Chassis motion, chassis acceleration, or suspension travel |
| A spacecraft instrument mounted on a flexible support | Periodic forces from rotating onboard equipment | Instrument motion and pointing error |

The **frequency** of an input matters as much as its amplitude. A structure may move substantially under a slowly varying load but respond quite differently when the same load oscillates rapidly. At some frequencies, the excitation can reinforce the system's natural motion and produce a large response. At others, a suspension or flexible mounting system can reduce the motion transmitted to the supported equipment.

These observations lead to practical questions. How much will a structure move at a particular operating speed? Will the response become large near a natural frequency? How does changing stiffness or damping affect motion across the operating range? Frequency response provides a way to answer these questions using the transfer function, without deriving a new time-domain solution for every input frequency.

:::{admonition} Example: A repeating road profile
:class: example
:name: ch7-example-road-frequency

Suppose a road has a sinusoidal height profile with amplitude $a$ and spatial wavelength $\lambda$. If a car travels at a constant speed $v$, its horizontal position is $r(t)=vt$, and the road displacement encountered by the wheel is

```{math}
u(t)=a\cos\left(\frac{2\pi r(t)}{\lambda}\right)
=a\cos\left(\frac{2\pi v}{\lambda}t\right).
```

The temporal frequency is therefore $f=v/\lambda$, or $\omega=2\pi v/\lambda$ in radians per second. Increasing the car's speed changes the excitation frequency even though the road's height and shape remain the same. The quarter-car transfer function from Chapter 6 can tell us how the chassis responds at each of these frequencies.
:::

## Representing oscillatory inputs

### A single sinusoid

A sinusoidal input can be written as

```{math}
:label: eq-ch7-sinusoidal-input
u(t)=A\cos(\omega t+\psi),
```

where $A\geq0$ is the **amplitude**, $\omega>0$ is the **angular frequency**, and $\psi$ is the **phase**. The amplitude has the units of the input: meters for road displacement, for example, or newtons for an applied force. The argument of the cosine is measured in radians. Angular frequency, frequency in cycles per second, and period are related by

```{math}
\omega=2\pi f,
\qquad T=\frac{1}{f}=\frac{2\pi}{\omega}.
```

The phase specifies where the signal lies within its cycle at the chosen time origin. A sine is also covered by this representation because $\sin(\omega t)=\cos(\omega t-\pi/2)$. We can therefore develop the analysis using cosine inputs and recover the corresponding sine results by changing the phase.

### More complex inputs as sums of sinusoids

Real engineering inputs need not be pure sinusoids. A repeating force may have several peaks in each cycle, and a measured signal may combine components from several pieces of equipment. **Fourier analysis** allows us to describe many such signals in terms of their frequency components.

For a sufficiently regular periodic input with period $T_0$, a Fourier series has the form

```{math}
:label: eq-ch7-fourier-series
u(t)=\bar u+\sum_{n=1}^{\infty}A_n\cos(n\omega_0t+\psi_n),
\qquad \omega_0=\frac{2\pi}{T_0}.
```

Here, $\bar u$ is the mean value, and the frequencies $n\omega_0$ are **harmonics** of the fundamental frequency $\omega_0$. Their amplitudes and phases describe how much each sinusoid contributes to the waveform. In practice, we often approximate the input using a finite number of significant components. At a jump discontinuity, the Fourier series converges to the average of the two one-sided limits; the signal need not be smooth everywhere for this representation to be useful.

For example, the input

```{math}
:label: eq-ch7-three-frequency-input
u(t)=\sin(\omega_0t)
+0.4\sin(2\omega_0t+\pi/3)
+0.2\cos(3\omega_0t)
```

is periodic but is not itself a single sinusoid. Its three components add to give the waveform in {numref}`fig-ch7-sinusoidal-superposition`.

```{figure} figs/frequency-input-superposition.svg
:name: fig-ch7-sinusoidal-superposition
:alt: Three sinusoidal components at a fundamental angular frequency and its second and third harmonics are plotted above their sum. The combined waveform repeats but has a shape different from a single sine wave.
:width: 100%
:align: center

A more complex periodic input built from three sinusoids. Here, $\omega_0=2\pi$ rad/s, so the fundamental period is one second. Both panels show two fundamental periods.
```

A nonperiodic signal generally requires a continuous range of frequencies rather than only integer multiples of one fundamental frequency. The Fourier transform provides that description for suitable signals. We will use this idea as motivation; calculating Fourier coefficients and transforms is beyond the scope of this chapter.

Why does this decomposition help with system analysis? Recall the **superposition principle** from Chapter 2. If an input is a sum of components, the zero-initial-state output of an LTI system is the sum of the outputs due to those components. Once we know the response to one sinusoid at an arbitrary frequency, we can apply that result to each component and add the responses. For an infinite series or a Fourier integral, this step requires suitable convergence conditions; finite sums already illustrate the principle we need here.

This is the reason for studying sinusoidal inputs: they are building blocks for more complex signals, and linearity lets us analyze those building blocks separately.

## Frequency response of an LTI system

Consider a causal, finite-dimensional LTI input-output model with a **proper, real-coefficient transfer function**. Here, proper means that the numerator degree does not exceed the denominator degree. Write the transfer function as

```{math}
G(s)=\frac{X(s)}{U(s)}.
```

Assume that every pole of $G(s)$ lies strictly in the open left half-plane. This stability assumption ensures that the transient terms in the zero-initial-state output decay. We consider an input switched on at $t=0$ and take the initial state to be zero, as in the transfer-function calculations of the preceding chapters.

### Use a complex exponential to represent the input

Euler's formula gives

```{math}
e^{i\omega t}=\cos(\omega t)+i\sin(\omega t),
\qquad i^2=-1.
```

For the derivation, introduce the auxiliary complex input $u_c(t)=e^{i\omega t}$ for $t\geq0$. The subscript $c$ distinguishes this calculation from the physical real-valued input and output. Because the system has real coefficients and is linear, the real part of its complex output is the response to $\cos(\omega t)$, and the imaginary part is the response to $\sin(\omega t)$. Complex notation lets us calculate both responses together; it does not require applying a complex force or displacement to a physical system.

Using the Laplace transform,

```{math}
U_c(s)=\frac{1}{s-i\omega},
\qquad
X_c(s)=\frac{G(s)}{s-i\omega}.
```

### Separate the input-frequency term from the transient

First suppose that the poles $p_1,\ldots,p_N$ of $G(s)$ are simple. Partial fractions give

```{math}
:label: eq-ch7-sinusoidal-partial-fractions
X_c(s)=\sum_{k=1}^{N}\frac{C_k}{s-p_k}
+\frac{a}{s-i\omega}.
```

The terms with denominators $s-p_k$ arise from the system's poles. The last term arises from the input's pole at $s=i\omega$. We want to find its coefficient $a$ without calculating every $C_k$.

Multiply {eq}`eq-ch7-sinusoidal-partial-fractions` by $s-i\omega$:

```{math}
G(s)=\sum_{k=1}^{N}C_k\frac{s-i\omega}{s-p_k}+a.
```

Now evaluate at $s=i\omega$. Since all $p_k$ lie in the open left half-plane, none equals $i\omega$. Each term in the sum vanishes, leaving

```{math}
a=G(i\omega).
```

Taking the inverse Laplace transform therefore gives

```{math}
:label: eq-ch7-complex-sinusoidal-response
x_c(t)=\underbrace{\sum_{k=1}^{N}C_ke^{p_kt}}_{\text{transient}}
+\underbrace{G(i\omega)e^{i\omega t}}_{\text{sinusoidal steady-state response}}.
```

Since $\operatorname{Re}(p_k)<0$, the transient terms decay. Repeated poles introduce terms proportional to $t^re^{p_kt}$, which also decay when $\operatorname{Re}(p_k)<0$, so the same steady-state result applies.

The remaining response is

```{math}
x_{c,\mathrm{ss}}(t)=G(i\omega)e^{i\omega t},
\qquad
x_c(t)-x_{c,\mathrm{ss}}(t)\longrightarrow0
\quad\text{as }t\to\infty.
```

Notice that the steady-state response continues to oscillate. It is the **difference** between the total response and the steady-state response that approaches zero; the output itself generally has no constant final value. The final-value theorem used for settling step responses is therefore not the tool for finding this sinusoidal steady state.

### Recover the amplitude and phase of the real output

Before interpreting the result, look again at $x_{c,\mathrm{ss}}(t)=G(i\omega)e^{i\omega t}$. This is generally a **complex-valued signal**: at each time, it can have both real and imaginary parts. Yet the displacement, force, or other physical output we want to predict is real. Why has the calculation produced a complex output?

Recall the input we chose for the derivation:

```{math}
u_c(t)=e^{i\omega t}=\cos(\omega t)+i\sin(\omega t).
```

A real LTI model driven by a real input from a real initial state produces a real output. Here, however, we deliberately introduced a complex input to carry out two real calculations together. By linearity, its complex output combines the response to the cosine input in its real part and the response to the sine input in its imaginary part. The same correspondence holds after the transient decays:

```{math}
x_{c,\mathrm{ss}}(t)
=x_{\mathrm{cos},\mathrm{ss}}(t)+i\,x_{\mathrm{sin},\mathrm{ss}}(t),
```

where $x_{\mathrm{cos},\mathrm{ss}}$ is the steady-state response to $\cos(\omega t)$ and $x_{\mathrm{sin},\mathrm{ss}}$ is the steady-state response to $\sin(\omega t)$. Thus, the complex result is expected. To recover the physical responses, we must **equate the corresponding real and imaginary parts**.

To make those parts explicit, first write the complex number $G(i\omega)$ in polar form:

```{math}
G(i\omega)=M(\omega)e^{i\phi(\omega)},
\qquad
M(\omega)=|G(i\omega)|,
\qquad
\phi(\omega)=\angle G(i\omega).
```

Using Euler's formula again, the complex steady-state response becomes

```{math}
\begin{aligned}
x_{c,\mathrm{ss}}(t)
&=M(\omega)e^{i(\omega t+\phi(\omega))}\\
&=M(\omega)\cos\bigl(\omega t+\phi(\omega)\bigr)
+iM(\omega)\sin\bigl(\omega t+\phi(\omega)\bigr).
\end{aligned}
```

Matching real and imaginary parts therefore gives

```{math}
\begin{aligned}
x_{\mathrm{cos},\mathrm{ss}}(t)
&=\operatorname{Re}\{x_{c,\mathrm{ss}}(t)\}
=M(\omega)\cos\bigl(\omega t+\phi(\omega)\bigr),\\
x_{\mathrm{sin},\mathrm{ss}}(t)
&=\operatorname{Im}\{x_{c,\mathrm{ss}}(t)\}
=M(\omega)\sin\bigl(\omega t+\phi(\omega)\bigr).
\end{aligned}
```

Both real inputs produce real steady-state outputs, with the same amplitude scaling $M(\omega)$ and phase shift $\phi(\omega)$.
In summary, for a BIBO stable LTI system, if the input is a sinusodal with angular frequency $\omega$ (either sine or cosine, it does not matter), the output response is also a sinsusoidal with the same frequency, but the magnitude is scaled by $|G(i\omega)|$ and there is a phase shift of $\angle G(i\omega)$.


```{figure} figs/frequency-sinusoidal-block-diagram.svg
:name: fig-ch7-sinusoidal-block-diagram
:alt: A sine input u(t) equals sin omega t enters a stable LTI system block labeled G(s). The steady-state output is x ss(t) equals the magnitude of G(i omega) times sin of omega t plus the argument of G(i omega). The input and steady-state output have the same frequency, with an amplitude scaling and phase shift.
:width: 100%
:align: center

Sinusoidal steady-state input-output relationship for a stable LTI system. A unit-amplitude sine input produces an output with amplitude $|G(i\omega)|$ and phase shift $\angle G(i\omega)$. The diagram shows the response after the transient has decayed.
```

:::{admonition} Definition (Frequency response)
:class: definition
:name: ch7-frequency-response-definition

For a stable LTI system with transfer function $G(s)$, its **frequency response** is $G(i\omega)$, obtained by evaluating the transfer function on the imaginary axis, $s=i\omega$.

At each frequency, the **magnitude** $|G(i\omega)|$ gives the ratio of the steady-state output amplitude to the input amplitude, and the **phase** $\angle G(i\omega)$ gives the output's phase shift relative to the input. A sinusoidal input produces a sinusoidal steady-state output at the **same frequency**, with the amplitude scaling and phase shift illustrated in {numref}`fig-ch7-sinusoidal-block-diagram`.
:::

If input and output have different units, the magnitude has units of output per input. For example, a force-to-displacement frequency response has units of m/N, whereas the road-to-chassis displacement frequency response is dimensionless. When the input and output have the same units, a magnitude greater than one indicates amplitude amplification, and a magnitude less than one indicates attenuation. Phase is an angle; a negative phase represents a lag relative to the input, with phase understood modulo $2\pi$.

```{margin} Computing the phase
For $G(i\omega)=a+ic$, use $\operatorname{atan2}(c,a)$ to select the correct quadrant. The expression $\tan^{-1}(c/a)$ alone can give the wrong angle. If $G(i\omega)=0$, the output amplitude at that frequency is zero and its phase is undefined. See the [complex-numbers appendix](a03-complex-numbers.md) for a review.
```

### What if the system is not BIBO stable?

The partial-fraction calculation above does not require BIBO stability until we discard the terms associated with the system's poles. Provided $G(s)$ has no pole at $s=i\omega$, the response to the auxiliary input $e^{i\omega t}$ can still be written as

```{math}
x_c(t)=x_h(t)+G(i\omega)e^{i\omega t},
```

where $x_h(t)$ contains the homogeneous, or natural-response, terms associated with the system's poles. These terms enforce the initial conditions and can be present even when the system starts from rest.

For a real input $u(t)=A\sin(\omega t+\psi)$, taking the imaginary part of the corresponding complex calculation still gives the **sinusoidal particular solution**

```{math}
x_p(t)=A|G(i\omega)|\sin\bigl(\omega t+\psi+\angle G(i\omega)\bigr).
```

The interpretation changes because the remaining natural-response terms need not decay. Right-half-plane poles can produce growing terms, while imaginary-axis poles can produce persistent terms. Consequently, $x_p(t)$ need not describe the output approached at long times. If $i\omega$ itself is a pole, $G(i\omega)$ is undefined and the calculation must account for resonance, which can produce terms such as $t\sin(\omega t)$.

For example, $G(s)=1/(s-1)$ driven by $u(t)=\cos t$ from zero initial state gives

```{math}
x(t)=\underbrace{\frac12e^t}_{\text{growing natural response}}
+\underbrace{\frac{-\cos t+\sin t}{2}}_{\text{sinusoidal particular solution}}.
```

Evaluating $G(i)$ correctly predicts the sinusoidal term, but the growing term prevents the output from approaching it. We can therefore evaluate and plot $G(i\omega)$ for a non-BIBO-stable system wherever it is finite; we must retain the natural-response terms when interpreting the system's actual motion.

### Worked examples

:::{admonition} Example: A first-order system
:class: example
:name: ch7-example-first-order-frequency-response

Consider the transfer function

```{math}
G(s)=\frac{2}{s+4}.
```

Setting $s=i\omega$ gives $G(i\omega)=2/(4+i\omega)$. Its magnitude and phase are

```{math}
M(\omega)=\frac{2}{\sqrt{16+\omega^2}},
\qquad
\phi(\omega)=-\tan^{-1}\left(\frac{\omega}{4}\right).
```

At $\omega=4$ rad/s,

```{math}
M(4)=\frac{1}{2\sqrt{2}},
\qquad \phi(4)=-\frac{\pi}{4}.
```

Thus, for $u(t)=\cos(4t)$ applied from zero initial state, the steady-state output is

```{math}
x_{\mathrm{ss}}(t)=\frac{1}{2\sqrt{2}}\cos(4t-\pi/4).
```

The output oscillates at the same frequency as the input, with amplitude approximately $0.354$ and a phase lag of $45^\circ$. At this frequency, that lag corresponds to a time shift of $(\pi/4)/4=\pi/16\approx0.196$ s.

For comparison, taking the inverse Laplace transform of $X(s)=2s/[(s+4)(s^2+16)]$ gives the complete response,

```{math}
x(t)=\frac14\bigl[\cos(4t)+\sin(4t)-e^{-4t}\bigr]
=x_{\mathrm{ss}}(t)-\frac14e^{-4t}.
```

The transient makes $x(0)=0$, even though $x_{\mathrm{ss}}(0)=1/4$. As shown in {numref}`fig-ch7-sinusoidal-response`, the complete response approaches the oscillating steady-state response as the exponential term decays.

```{figure} figs/frequency-sinusoidal-response.svg
:name: fig-ch7-sinusoidal-response
:alt: A unit-amplitude cosine input at 4 radians per second is plotted above the complete and steady-state outputs of the system 2 divided by s plus 4. The complete output starts at zero and approaches a smaller cosine with a phase lag of 45 degrees as its exponential transient decays.
:width: 100%
:align: center

Sinusoidal input and output for $G(s)=2/(s+4)$. The complete output and the steady-state output differ initially, then become indistinguishable as the transient decays. The input and steady-state output have the same period.
```
:::

:::{admonition} Example: A system with a zero and two poles
:class: example
:name: ch7-example-pole-zero-frequency-response

Consider a transfer function with one zero and two poles,

```{math}
G(s)=\frac{6(s+10)}{(s+1)(s+100)}.
```

At $s=i\omega$,

```{math}
G(i\omega)=\frac{6(10+i\omega)}{(1+i\omega)(100+i\omega)}.
```

Magnitudes multiply in a product and divide in a quotient, so

```{math}
M(\omega)=\frac{6\sqrt{100+\omega^2}}
{\sqrt{1+\omega^2}\sqrt{10000+\omega^2}}.
```

Angles add in a product and subtract in a quotient. Since each factor $a+i\omega$ here has $a>0$ and $\omega>0$, its angle is $\tan^{-1}(\omega/a)$. Therefore,

```{math}
\phi(\omega)=\tan^{-1}\left(\frac{\omega}{10}\right)
-\tan^{-1}(\omega)
-\tan^{-1}\left(\frac{\omega}{100}\right).
```

For an input $A\cos(\omega t+\psi)$, the steady-state output is $AM(\omega)\cos(\omega t+\psi+\phi(\omega))$. These expressions give the magnitude and phase directly at any chosen frequency, without computing a full inverse Laplace transform for each case.
:::

### Return to a sum of sinusoidal inputs

Combining the frequency-response result with superposition completes the connection to Fourier decomposition. For a finite approximation

```{math}
u(t)=\bar u+\sum_{n=1}^{N}A_n\cos(n\omega_0t+\psi_n),
```

the steady-state output is

```{math}
:label: eq-ch7-multifrequency-steady-state
x_{\mathrm{ss}}(t)=\bar u\,G(0)
+\sum_{n=1}^{N}A_n|G(in\omega_0)|
\cos\bigl(n\omega_0t+\psi_n+\angle G(in\omega_0)\bigr).
```

The constant component is scaled by the static gain $G(0)$, while each oscillatory component is scaled and shifted according to the frequency response at its own frequency. Different components can be amplified or attenuated by different amounts, so the output waveform can have a different shape from the input even though no new frequencies are generated in the steady-state response of the LTI model. At a frequency where the gain is zero, that component contributes no steady-state output.

The central calculation is therefore to evaluate $G(i\omega)$ across the frequencies present in the input. Bode plots provide a convenient way to display this magnitude and phase information; their construction and sketching rules will be developed separately.

## Knowledge check

```{exercise} Knowledge check
:label: ch7-knowledge-check

Unless stated otherwise, consider a stable LTI system with real coefficients and zero initial state.

1. Why can two sinusoidal inputs with the same amplitude but different frequencies produce different output amplitudes? How can changing a car's speed change the frequency of a road input without changing the road profile?
2. For $u(t)=3\cos(4\pi t+\pi/6)$, identify the amplitude, angular frequency, frequency in hertz, period, and phase. Take $t$ in seconds.
3. Why is studying a single sinusoidal input useful when an engineering input is not a pure sinusoid? What role does superposition play?
4. In the derivation, we use $u_c(t)=e^{i\omega t}$. Why is its output generally complex? Which real input produces the real part of that output, and which produces the imaginary part?
5. Why do we require the system's poles to lie strictly in the open left half-plane when deriving the sinusoidal steady-state response? Does the output approach a constant as $t\to\infty$?
6. Suppose $G(2i)=0.5e^{-i\pi/3}$. For $u(t)=4\sin(2t+\pi/6)$, find the steady-state output, its amplitude, and its phase shift relative to the input. Does this expression necessarily give the complete output immediately after the input is applied?
7. What units does $|G(i\omega)|$ have for a force input and displacement output? How does this compare with the road-displacement-to-chassis-displacement model?
8. For $u(t)=1+2\cos t+0.5\sin(3t)$, which values of $G(s)$ are needed to determine the steady-state output? Write that output in terms of those values. Can the steady-state output contain a nonzero component at angular frequency $2$ rad/s?
```

:::{admonition} Solutions: Knowledge check
:class: dropdown

1. **The frequency response depends on frequency.** The output amplitude is the input amplitude multiplied by $|G(i\omega)|$, which can differ at the two frequencies. For a repeating road profile of wavelength $\lambda$, driving at speed $v$ gives $f=v/\lambda$, so changing the speed changes the temporal frequency while preserving the road's height profile.

2. **$A=3$, $\omega=4\pi$ rad/s, $f=2$ Hz, $T=0.5$ s, and $\psi=\pi/6$.** Use $f=\omega/(2\pi)$ and $T=1/f$.

3. **Many inputs can be represented or approximated by sums of sinusoids.** Fourier series describe suitable periodic inputs, while Fourier transforms describe suitable nonperiodic inputs. Superposition lets us calculate the response to each component separately and add the results.

4. **The auxiliary input is itself complex: $e^{i\omega t}=\cos(\omega t)+i\sin(\omega t)$.** For a real-coefficient system, the output's real part is the response to the cosine input, and its imaginary part is the response to the sine input. This packages two real calculations into one complex calculation.

5. **Strictly left-half-plane poles make the transient terms decay.** The remaining output generally continues to oscillate, so it does not approach a constant. Instead, $x(t)-x_{\mathrm{ss}}(t)\to0$. Without this stability assumption, natural-response terms can persist or grow, and the stated asymptotic result need not hold.

6. **$x_{\mathrm{ss}}(t)=2\sin(2t-\pi/6)$.** The output amplitude is $4(0.5)=2$, and the phase shift relative to the input is $-\pi/3$, a lag of $60^\circ$. The output's phase relative to the time origin is $\pi/6-\pi/3=-\pi/6$. The complete output can also contain an initial transient; the formula describes its steady-state part.

7. **The force-to-displacement magnitude has units of m/N.** A road-displacement-to-chassis-displacement magnitude is dimensionless because both input and output have units of length. In general, frequency-response magnitude has units of output per input.

8. **Evaluate $G(0)$, $G(i)$, and $G(3i)$, then add the component responses:**

    ```{math}
    \begin{aligned}
    x_{\mathrm{ss}}(t)={}&G(0)
    +2|G(i)|\cos\bigl(t+\angle G(i)\bigr)\\
    &+0.5|G(3i)|\sin\bigl(3t+\angle G(3i)\bigr).
    \end{aligned}
    ```

    There is **no nonzero steady-state component at $2$ rad/s**, because that frequency is absent from the input and an LTI system does not generate new frequencies in its sinusoidal steady-state response. A component with zero gain contributes zero output and requires no phase assignment.
:::
