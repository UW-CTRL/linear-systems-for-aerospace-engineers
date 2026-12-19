(laplace-transform-reference)=
# Laplace Transform Reference

This page collects common one-sided Laplace transform pairs and properties used throughout the book. Read each pair from left to right to find a transform, or from right to left to find an inverse transform.

## Notation and conventions

We use

```{math}
F(s)=\mathcal{L}\{f(t)\}(s)=\int_0^\infty f(t)e^{-st}\,dt,
\qquad s\in\mathbb{C}.
```

All time-domain expressions in the tables apply for $t\geq 0$ and are taken to be zero for $t<0$. The symbol $H(t)$ denotes the **unit step**, so that $u(t)$ remains available for a system's input. We use the convention that an impulse at the origin contributes its full area: $\mathcal{L}\{\delta(t)\}=1$. When such impulses are present, the lower integration limit is understood as $0^-$.

Unless stated otherwise, $a$ is real, $\omega>0$, $T\geq 0$, and $n$ is a nonnegative integer. The **region of convergence** specifies the values of $s$ for which the transform exists.

## Basic signals

| Signal | $f(t)$ | $F(s)$ | Region of convergence |
| :--- | :--- | :--- | :--- |
| Unit impulse | $\delta(t)$ | $1$ | All $s$ |
| Delayed impulse | $\delta(t-T)$ | $e^{-Ts}$ | All $s$ |
| Unit step | $H(t)$ | $\dfrac{1}{s}$ | $\operatorname{Re}(s)>0$ |
| Constant | $A$ | $\dfrac{A}{s}$ | $\operatorname{Re}(s)>0$ for $A\neq 0$ |
| Ramp | $t$ | $\dfrac{1}{s^2}$ | $\operatorname{Re}(s)>0$ |
| Quadratic | $t^2$ | $\dfrac{2}{s^3}$ | $\operatorname{Re}(s)>0$ |
| Power | $t^n$ | $\dfrac{n!}{s^{n+1}}$ | $\operatorname{Re}(s)>0$ |
| Exponential | $e^{-at}$ | $\dfrac{1}{s+a}$ | $\operatorname{Re}(s)>-a$ |
| Exponentially weighted ramp | $te^{-at}$ | $\dfrac{1}{(s+a)^2}$ | $\operatorname{Re}(s)>-a$ |
| Exponentially weighted power | $t^n e^{-at}$ | $\dfrac{n!}{(s+a)^{n+1}}$ | $\operatorname{Re}(s)>-a$ |

The exponential pairs also cover growing signals: for example, taking $a=-2$ gives $\mathcal{L}\{e^{2t}\}=1/(s-2)$, with $\operatorname{Re}(s)>2$.

## Oscillatory and hyperbolic signals

| Signal | $f(t)$ | $F(s)$ | Region of convergence |
| :--- | :--- | :--- | :--- |
| Sine | $\sin(\omega t)$ | $\dfrac{\omega}{s^2+\omega^2}$ | $\operatorname{Re}(s)>0$ |
| Cosine | $\cos(\omega t)$ | $\dfrac{s}{s^2+\omega^2}$ | $\operatorname{Re}(s)>0$ |
| Exponentially weighted sine | $e^{-at}\sin(\omega t)$ | $\dfrac{\omega}{(s+a)^2+\omega^2}$ | $\operatorname{Re}(s)>-a$ |
| Exponentially weighted cosine | $e^{-at}\cos(\omega t)$ | $\dfrac{s+a}{(s+a)^2+\omega^2}$ | $\operatorname{Re}(s)>-a$ |
| Time-weighted sine | $t\sin(\omega t)$ | $\dfrac{2\omega s}{(s^2+\omega^2)^2}$ | $\operatorname{Re}(s)>0$ |
| Time-weighted cosine | $t\cos(\omega t)$ | $\dfrac{s^2-\omega^2}{(s^2+\omega^2)^2}$ | $\operatorname{Re}(s)>0$ |
| Hyperbolic sine | $\sinh(\omega t)$ | $\dfrac{\omega}{s^2-\omega^2}$ | $\operatorname{Re}(s)>\omega$ |
| Hyperbolic cosine | $\cosh(\omega t)$ | $\dfrac{s}{s^2-\omega^2}$ | $\operatorname{Re}(s)>\omega$ |

For vibration problems, the exponentially weighted sine and cosine pairs are particularly useful: when $a>0$, they describe oscillations with a decaying amplitude.

## Delayed and finite-duration signals

| Signal | $f(t)$ | $F(s)$ | Region of convergence |
| :--- | :--- | :--- | :--- |
| Delayed step | $H(t-T)$ | $\dfrac{e^{-Ts}}{s}$ | $\operatorname{Re}(s)>0$ |
| Delayed ramp | $(t-T)H(t-T)$ | $\dfrac{e^{-Ts}}{s^2}$ | $\operatorname{Re}(s)>0$ |
| Delayed exponential | $e^{-a(t-T)}H(t-T)$ | $\dfrac{e^{-Ts}}{s+a}$ | $\operatorname{Re}(s)>-a$ |
| Unit rectangular pulse, $T>0$ | $H(t)-H(t-T)$ | $\dfrac{1-e^{-Ts}}{s}$ | All $s$; value at $s=0$ is $T$ |

The rectangular pulse has a transform for every $s$ because the signal is nonzero only over a finite interval. Its apparent singularity at $s=0$ is removable.

## Transform properties

Let $F(s)=\mathcal{L}\{f(t)\}(s)$ and $G(s)=\mathcal{L}\{g(t)\}(s)$. The identities below hold where the required integrals converge and derivatives exist. In the derivative rows, $f'(t)$ and $f''(t)$ are ordinary derivatives for $t>0$, with right-hand initial values at $0^+$.

| Property | Time domain | $s$-domain |
| :--- | :--- | :--- |
| Linearity | $\alpha f(t)+\beta g(t)$ | $\alpha F(s)+\beta G(s)$ |
| Exponential shift | $e^{-at}f(t)$ | $F(s+a)$ |
| Time delay | $f(t-T)H(t-T)$ | $e^{-Ts}F(s)$ |
| Time scaling, $c>0$ | $f(ct)$ | $\dfrac{1}{c}F\!\left(\dfrac{s}{c}\right)$ |
| First derivative | $f'(t)$ | $sF(s)-f(0^+)$ |
| Second derivative | $f''(t)$ | $s^2F(s)-sf(0^+)-f'(0^+)$ |
| Integration in time | $\displaystyle\int_0^t f(\tau)\,d\tau$ | $\dfrac{F(s)}{s}$ |
| Multiplication by time | $tf(t)$ | $-\dfrac{dF}{ds}$ |
| Multiplication by a power of time | $t^n f(t)$ | $(-1)^n\dfrac{d^n F}{ds^n}$ |
| Convolution | $\displaystyle(f*g)(t)=\int_0^t f(\tau)g(t-\tau)\,d\tau$ | $F(s)G(s)$ |

For example, if $F(s)$ converges for $\operatorname{Re}(s)>\sigma_0$, then $F(s+a)$ converges for $\operatorname{Re}(s)>\sigma_0-a$. For a sum or product of transforms, a common region of convergence gives a valid region, although cancellations can sometimes enlarge it.

## Periodic signals

If $f(t)$ repeats with period $P>0$, so that $f(t+P)=f(t)$ for $t\geq 0$, its transform can be calculated from a single period:

```{math}
F(s)=\frac{\displaystyle\int_0^P f(t)e^{-st}\,dt}{1-e^{-Ps}},
\qquad \operatorname{Re}(s)>0,
```

provided $f$ is integrable over one period. This formula is useful for repeated pulses and other periodic inputs.

## Initial and final values

These results can sometimes give the starting or long-term value of a response without computing its full inverse transform.

| Result | Formula | Conditions |
| :--- | :--- | :--- |
| Initial-value theorem | $\displaystyle f(0^+)=\lim_{s\to+\infty}sF(s)$ | The signal has a finite right-hand limit at $0$ and satisfies the usual transform regularity conditions; it has no impulse at the origin. |
| Final-value theorem for rational transforms | $\displaystyle\lim_{t\to\infty}f(t)=\lim_{s\to 0}sF(s)$ | After cancellations, every pole of $sF(s)$ lies strictly in the open left half-plane. |

Check the final-value theorem's pole condition before using it. A growing or persistently oscillating response does not have a finite final value, even if substituting $s=0$ into $sF(s)$ gives a finite number.

## Using the tables to find an inverse transform

Rewrite the expression to match the entries above. In particular, factor denominators for partial fractions, complete the square for oscillatory pairs, and adjust numerators to match the table exactly. For example,

```{math}
\frac{6}{(s+2)^2+9}
=2\frac{3}{(s+2)^2+3^2}
\quad\Longleftrightarrow\quad
2e^{-2t}\sin(3t).
```

The {ref}`worked examples in Chapter 3 <worked-examples>` illustrate these techniques.

## Knowledge check

```{exercise} Knowledge check
:label: appendix-laplace-table-knowledge-check

1. Use the tables to find the transform of $te^{-2t}$ and its region of convergence. Then invert $6/[(s+1)^2+9]$.
2. What is the transform of $e^{-(t-2)}H(t-2)$? How does the factor $H(t-2)$ affect the signal?
3. Write the one-sided Laplace transform of $\ddot{x}(t)$, including the initial displacement and velocity. When may we omit those initial-value terms?
4. For $F(s)=s/(s^2+4)$, can the final-value theorem justify $\lim_{t\to\infty}f(t)=0$? Check its pole condition and identify $f(t)$.
```

:::{admonition} Solutions: Knowledge check
:class: dropdown

1. **$\mathcal{L}\{te^{-2t}\}=1/(s+2)^2$, with $\operatorname{Re}(s)>-2$.** The inverse transform is $2e^{-t}\sin(3t)$ for $t\ge0$, obtained by matching the weighted-sine pair.
2. **$e^{-2s}/(s+1)$, with $\operatorname{Re}(s)>-1$.** The signal is zero before $t=2$ and then begins the delayed exponential decay.
3. **$s^2X(s)-sx(0^+)-\dot{x}(0^+)$.** The initial-value terms vanish when both initial displacement and velocity are zero.
4. **No.** The function $sF(s)=s^2/(s^2+4)$ has poles at $\pm2i$. The signal is $f(t)=\cos(2t)$, which does not approach a constant, despite the finite algebraic limit of $sF(s)$ at zero.
:::
