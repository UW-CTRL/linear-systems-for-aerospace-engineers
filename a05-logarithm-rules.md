(logarithm-rules-reference)=
# Logarithm rules

Logarithms turn multiplication into addition and powers into scale factors. These properties are central to Bode plots: they let us combine the magnitude contributions of individual transfer-function factors by adding or subtracting curves. This appendix reviews the identities and conventions used in the [Bode plot sketching chapter](08-bode-plot-sketching.md).

## Definition and common bases

A logarithm answers the question: to what power must a base be raised to obtain a given number? For a base $b>0$, $b\neq1$, and an argument $x>0$,

```{math}
\log_b x=y
\quad\Longleftrightarrow\quad
b^y=x.
```

For example, $\log_{10}1000=3$ because $10^3=1000$. The **common logarithm** has base ten, written $\log_{10}x$, while the **natural logarithm** has base $e$, written $\ln x$. In Bode magnitude plots, we use base ten.

The basic inverse relationships are

```{math}
b^{\log_b x}=x,
\qquad \log_b(b^y)=y.
```

In particular, $\log_b1=0$ and $\log_bb=1$. These are real-logarithm identities: zero and negative numbers do not have a real logarithm. Complex logarithms require additional conventions and are outside the scope of this appendix.

## Product, quotient, and power rules

For $x,y>0$ and a real exponent $p$, the following rules hold:

| Rule | Identity |
| :--- | :--- |
| Product | $\log_b(xy)=\log_bx+\log_by$ |
| Quotient | $\log_b(x/y)=\log_bx-\log_by$ |
| Power | $\log_b(x^p)=p\log_bx$ |
| Reciprocal | $\log_b(1/x)=-\log_bx$ |
| Square root | $\log_b\sqrt{x}=\tfrac12\log_bx$ |

The product rule follows directly from exponent laws. If $x=b^u$ and $y=b^v$, then $xy=b^{u+v}$, so $\log_b(xy)=u+v$. The quotient and power rules follow in the same way.

:::{admonition} Example: Expanding a logarithm
:class: example

For $x,y>0$,

```{math}
\begin{aligned}
\log_{10}\left(\frac{1000x^2}{y}\right)
&=\log_{10}1000+\log_{10}(x^2)-\log_{10}y\\
&=3+2\log_{10}x-\log_{10}y.
\end{aligned}
```

Conversely, these steps can be reversed to combine a sum or difference of logarithms into one logarithm.
:::

There is **no corresponding rule for the logarithm of a sum**. In general,

```{math}
\log_b(x+y)\neq\log_bx+\log_by.
```

For example, $\log_{10}(1+1)=\log_{10}2\neq0$, whereas $\log_{10}1+\log_{10}1=0$. We must also distinguish $\log_b(x^p)=p\log_bx$ from $(\log_bx)^p$: the latter raises the logarithm itself to a power.

## Changing the base

For any valid logarithm bases $b$ and $c$,

```{math}
\log_bx=\frac{\log_cx}{\log_cb}.
```

In particular,

```{math}
\log_{10}x=\frac{\ln x}{\ln10}.
```

This is useful when a calculation provides natural logarithms but the desired result uses base ten. Always check the base specified by a formula or software function.

## Logarithmic frequency axes and decades

On a logarithmic axis, equal distances represent equal **ratios**, rather than equal differences. Frequencies $1$, $10$, $100$, and $1000$ rad/s are equally spaced on a base-ten logarithmic axis because their base-ten logarithms are $0$, $1$, $2$, and $3$.

A factor-of-ten increase in frequency is called a **decade**. Both $1$ to $10$ rad/s and $20$ to $200$ rad/s span one decade. More generally, the number of decades between two positive frequencies is

```{math}
\log_{10}\left(\frac{\omega_2}{\omega_1}\right).
```

The ratio is dimensionless, and both frequencies must be expressed in the same units. A logarithmic frequency axis cannot include $\omega=0$; low-frequency behavior is described by approaching zero from positive frequencies.

## Magnitude ratios in decibels

For a positive, dimensionless **amplitude ratio** $M$, its value in decibels is

```{math}
M_{\mathrm{dB}}=20\log_{10}M.
```

To recover the amplitude ratio from its decibel value, use

```{math}
M=10^{M_{\mathrm{dB}}/20}.
```

| Amplitude ratio $M$ | $20\log_{10}M$ |
| :--- | :--- |
| $0.1$ | $-20$ dB |
| $0.5$ | Approximately $-6.02$ dB |
| $1$ | $0$ dB |
| $2$ | Approximately $6.02$ dB |
| $10$ | $20$ dB |

A negative decibel value means an amplitude ratio below one; it does not mean a negative amplitude. As $M\to0^+$, the decibel value tends to $-\infty$. This is a limit, since $\log_{10}0$ is undefined.

Decibels describe ratios. If a frequency-response magnitude has units, such as m/N, its decibel value requires a reference magnitude with the same units: $20\log_{10}(M/M_{\mathrm{ref}})$. For a dimensionless displacement-to-displacement transfer function, $M=|G(i\omega)|$ is already a ratio. The factor $20$ applies to amplitude ratios; power ratios use $10\log_{10}$ instead.

## Why transfer-function factors add in a Bode magnitude plot

Consider the dimensionless transfer function

```{math}
G(s)=K\frac{1+s/\omega_z}
{(1+s/\omega_1)(1+s/\omega_2)},
```

where $K\neq0$ is real and the three frequency parameters are positive. Its magnitude is a product and quotient of positive factors. Applying the logarithm rules gives

```{math}
\begin{aligned}
20\log_{10}|G(i\omega)|
={}&20\log_{10}|K|\\
&+20\log_{10}|1+i\omega/\omega_z|\\
&-20\log_{10}|1+i\omega/\omega_1|\\
&-20\log_{10}|1+i\omega/\omega_2|.
\end{aligned}
```

The gain and numerator-factor contributions add, while denominator-factor contributions subtract. This logarithmic identity is **exact**; approximations enter when we replace each factor's magnitude curve with a simpler sketch. A negative $K$ contributes the same magnitude as $|K|$; its sign is accounted for separately in the phase plot.

The power rule also explains slopes measured in dB per decade. If $M=(\omega/\omega_{\mathrm{ref}})^n$, then

```{math}
M_{\mathrm{dB}}=20n\log_{10}\left(\frac{\omega}{\omega_{\mathrm{ref}}}\right).
```

Increasing $\omega$ by a factor of ten increases the logarithm by one, so the magnitude changes by $20n$ dB. This gives a straight line with slope $20n$ dB per decade on a Bode magnitude plot.

## Knowledge check

```{exercise} Knowledge check
:label: appendix-logarithm-knowledge-check

1. Evaluate $\log_{10}1000$ and $\log_{10}0.01$. How does $\ln x$ differ from $\log_{10}x$?
2. For $x,y>0$, expand $\log_{10}(100x^2/y)$. Can the same product rule be used to split $\log_{10}(x+y)$?
3. How many decades separate $2$ and $200$ rad/s? Why can a logarithmic frequency axis not include zero?
4. What change in decibels corresponds to multiplying an amplitude ratio by $100$? If a magnitude is proportional to $\omega^{-2}$, what is its slope in dB per decade?
```

:::{admonition} Solutions: Knowledge check
:class: dropdown

1. **$3$ and $-2$, respectively.** The natural logarithm $\ln x$ uses base $e$, while $\log_{10}x$ uses base ten.
2. **$2+2\log_{10}x-\log_{10}y$.** There is no rule that replaces the logarithm of a sum with the sum of logarithms.
3. **Two decades**, since $\log_{10}(200/2)=2$. The real logarithm of zero is undefined, so zero cannot be placed at a finite point on that axis.
4. **An increase of $40$ dB**, since $20\log_{10}100=40$. A magnitude proportional to $\omega^{-2}$ has slope $-40$ dB per decade.
:::
