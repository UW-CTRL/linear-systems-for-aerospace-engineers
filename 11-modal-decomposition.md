# Modal decomposition

In the previous chapter, we represented MDOF systems using vectors and matrices and derived their time responses in state-space form. Here we use $\mathbf{x}(t)$ for the displacement coordinates and $\mathbf{q}(t)=[\mathbf{x}(t)^T,\dot{\mathbf{x}}(t)^T]^T$ for the full state, containing both positions and velocities. When the input is zero, the state dynamics and their solution are

```{math}
\dot{\mathbf{q}}=A\mathbf{q},
\qquad
\mathbf{q}(t)=e^{At}\mathbf{q}(0).
```

This expression gives the complete initial-state response. To interpret that response physically, we want to understand which parts of the system move together, which frequencies appear, and how the initial displacement and velocity determine the resulting motion. **Modal decomposition** addresses these questions by expressing the response as a combination of simpler, characteristic patterns of motion called **modes**. The eigenvectors describe how the state variables participate in these patterns, while the eigenvalues determine their time dependence. When $A$ has a complete set of independent eigenvectors, a change of coordinates based on those vectors separates the coupled dynamics into independent equations.

We begin directly with the state-space dynamics and a specified initial state. By expressing the state in an eigenvector basis, we will see how the initial condition determines the contribution of each mode and how those contributions combine to produce the full response.

## A change of coordinates: Eigendecomposition

The [linear algebra refresher](a06-linear-algebra.md) reviews bases, eigendecomposition, and matrix exponential properties used in the derivation below.

Consider the LTI system with no applied input,

```{math}
\dot{\mathbf{q}}=A\mathbf{q},
\qquad
\mathbf{q}(0)=\mathbf{q}_0,
```

where $\mathbf{q}\in\mathbb{R}^{N}$ and $A\in\mathbb{R}^{N\times N}$. Here $N$ is the number of state variables; for the augmented position-and-velocity state introduced above, $N=2n$. We already know that $\mathbf{q}(t)=e^{At}\mathbf{q}_0$, but the matrix exponential does not immediately reveal how the individual modes contribute to this motion. Can a change of coordinates make that structure easier to see?

Assume that $A$ has $N$ linearly independent eigenvectors $\mathbf{v}_1,\ldots,\mathbf{v}_N$, with corresponding eigenvalues $\lambda_1,\ldots,\lambda_N$. We can then write its **eigendecomposition** as

```{math}
A=VDV^{-1},
\qquad
V=\begin{bmatrix}\mathbf{v}_1&\cdots&\mathbf{v}_N\end{bmatrix},
\qquad
D=\operatorname{diag}(\lambda_1,\ldots,\lambda_N).
```

The columns of $V$ form a basis for the state. Although $A$ is real, its eigenvalues and eigenvectors may be complex. The assumption of independent eigenvectors is essential: it makes $V$ invertible and allows us to use this basis to separate the dynamics.

### Express the dynamics in the eigenvector basis

Define a new coordinate vector

```{math}
\mathbf{z}=V^{-1}\mathbf{q},
\qquad
\mathbf{q}=V\mathbf{z}.
```

The entries of $\mathbf{z}$ describe how much of each eigenvector is needed to reconstruct the state. Because $V$ is constant, differentiating this change of coordinates gives

```{math}
\dot{\mathbf{z}}
=V^{-1}\dot{\mathbf{q}}
=V^{-1}A\mathbf{q}
=V^{-1}(VDV^{-1})V\mathbf{z}
=D\mathbf{z}, \quad \Rightarrow \quad \dot{\mathbf{z}} = D\mathbf{z}
```

This final expression reveals the benefit of using the eigenvector basis. The vector $\mathbf{z}$ contains the coordinates of the state in this basis. Because $D$ is diagonal, each coordinate satisfies $\dot{z}_i=\lambda_i z_i$: its rate of change depends only on its own value and the corresponding eigenvalue. The transformed equations are therefore **decoupled**, so we can solve them independently. In the original coordinates, $\dot{\mathbf{q}}=A\mathbf{q}$, off-diagonal entries of $A$ can make the rate of change of one state variable depend on other state variables. The change of basis removes this coupling from the equations while describing the same underlying motion.

Wait...are we solving the same problem still?
Yes we are. We are simplying applying a clever change of variables. When replacing $A = VDV^{-1}$, we are essentially performing three operations. Reading the original dynamics from right to left,

```{math}
\dot{\mathbf{q}}
=\underbrace{V}_{\text{(transform back to original basis)}}
\underbrace{D}_{\text{(apply dynamics in eigenbasis)}}
\underbrace{V^{-1}\mathbf{q}}_{\text{(express state in eigenbasis})}.
```

This change of coordinates describes the same system in a different basis. Its advantage is that $D$ is diagonal: the transformed equations are independent scalar equations,

```{math}
\dot{z}_i=\lambda_i z_i,
\qquad i=1,\ldots,N.
```

We have replaced one coupled system with $N$ equations whose solutions we already know.
Thus all we need to do is solve these $N$ decoupled equations in the eigenbasis frame (very easy to do), and then convert it back to the original basis.

### Solve for the response and transform back

First express the initial state in the eigenvector basis (usually $\mathbf{q}_0$ is known):

```{math}
\mathbf{z}(0)=V^{-1}\mathbf{q}_0
=\begin{bmatrix}\alpha_1&\cdots&\alpha_N\end{bmatrix}^{T}.
```

Each coordinate then evolves according to its own eigenvalue,

```{math}
z_i(t)=\alpha_i e^{\lambda_i t},
\qquad
\mathbf{z}(t)=e^{Dt}\mathbf{z}(0),
```

where

```{math}
e^{Dt}=\operatorname{diag}\!\left(e^{\lambda_1t},\ldots,e^{\lambda_Nt}\right).
```

Finally, transform back to the original coordinates:

```{math}
\begin{aligned}
\mathbf{q}(t)
&=V\mathbf{z}(t)\\
&=Ve^{Dt}V^{-1}\mathbf{q}_0\\
&=\sum_{i=1}^{N}\alpha_i e^{\lambda_i t}\mathbf{v}_i.
\end{aligned}
```

The full response is a **linear combination of eigenvectors**, with time-dependent coefficients $\alpha_i e^{\lambda_i t}$. Each contribution $\alpha_i e^{\lambda_i t}\mathbf{v}_i$ is a mode of the response. The eigenvector describes the relative participation of the state variables, the eigenvalue determines how that contribution evolves, and the coefficient $\alpha_i$ is determined by the initial state. If $\alpha_i=0$, that mode is absent from this initial-state response.

The interpretation of the eigenvalues remains the same as in the previous chapter: their real parts determine growth or decay, while their imaginary parts determine oscillation. For real $A$ and a real initial state, complex modes occur in conjugate pairs whose contributions combine to give a real-valued response.

We have now obtained the initial-state response of $\dot{\mathbf{q}}=A\mathbf{q}$, with $\mathbf{q}(0)=\mathbf{q}_0$, for a diagonalizable matrix $A$. For mechanical systems, Newton's second law typically gives second-order equations in the $n$ displacement coordinates $\mathbf{x}$. Converting these equations to first-order form introduces the augmented state $\mathbf{q}=[\mathbf{x}^T,\dot{\mathbf{x}}^T]^T$, so $A$ is a $2n\times2n$ matrix. We therefore solve an eigenvalue problem with twice as many variables as the displacement vector we ultimately want to determine.



:::{admonition} Example: A two-state initial-value problem
:class: example

Find the response of

```{math}
\dot{\mathbf{q}}=A\mathbf{q},
\qquad
A=\begin{bmatrix}-3&1\\-2&0\end{bmatrix},
\qquad
\mathbf{q}(0)=\begin{bmatrix}3\\4\end{bmatrix},
```

where $\mathbf{q}=[q_1,q_2]^T$. In scalar form, the equations are $\dot q_1=-3q_1+q_2$ and $\dot q_2=-2q_1$, so the two state variables are coupled.

1. **Find the eigenvalues and eigenvectors.** The characteristic equation is

   ```{math}
   \det(\lambda I-A)
   =\det\begin{bmatrix}\lambda+3&-1\\2&\lambda\end{bmatrix}
   =\lambda^2+3\lambda+2
   =(\lambda+1)(\lambda+2)=0.
   ```

   The eigenvalues and a corresponding choice of eigenvectors are

   ```{math}
   \lambda_1=-1,\quad\mathbf{v}_1=\begin{bmatrix}1\\2\end{bmatrix},
   \qquad
   \lambda_2=-2,\quad\mathbf{v}_2=\begin{bmatrix}1\\1\end{bmatrix}.
   ```

2. **Express the initial state in the eigenvector basis.** Form

   ```{math}
   V=\begin{bmatrix}1&1\\2&1\end{bmatrix},
   \qquad
   D=\begin{bmatrix}-1&0\\0&-2\end{bmatrix},
   \qquad
   V^{-1}=\begin{bmatrix}-1&1\\2&-1\end{bmatrix}.
   ```

   With $\mathbf{z}=V^{-1}\mathbf{q}$, the initial modal coordinates are

   ```{math}
   \mathbf{z}(0)=V^{-1}\mathbf{q}_0
   =\begin{bmatrix}-1&1\\2&-1\end{bmatrix}\begin{bmatrix}3\\4\end{bmatrix}
   =\begin{bmatrix}1\\2\end{bmatrix}.
   ```

   Thus, $\alpha_1=1$ and $\alpha_2=2$: the initial state is $\mathbf{q}_0=\mathbf{v}_1+2\mathbf{v}_2$.

3. **Solve the decoupled equations.** In the eigenvector basis, $\dot{\mathbf{z}}=D\mathbf{z}$ gives

   ```{math}
   \dot z_1=-z_1,\quad z_1(0)=1,
   \qquad
   \dot z_2=-2z_2,\quad z_2(0)=2.
   ```

   Therefore,

   ```{math}
   z_1(t)=e^{-t},
   \qquad
   z_2(t)=2e^{-2t}.
   ```

4. **Transform back to the original state variables.** Using $\mathbf{q}=V\mathbf{z}$,

   ```{math}
   \begin{aligned}
   \mathbf{q}(t)
   &=e^{-t}\begin{bmatrix}1\\2\end{bmatrix}
   +2e^{-2t}\begin{bmatrix}1\\1\end{bmatrix}\\
   &=\begin{bmatrix}e^{-t}+2e^{-2t}\\2e^{-t}+2e^{-2t}\end{bmatrix}.
   \end{aligned}
   ```

   At $t=0$, this gives $\mathbf{q}(0)=[3,4]^T$, as required. Differentiating also confirms that $\dot{\mathbf{q}}(t)=A\mathbf{q}(t)$.

The solution is the sum of two modal contributions, each aligned with its eigenvector. Both decay because both eigenvalues are negative. The $e^{-2t}$ contribution decays faster, so at sufficiently late times the response is approximately $\mathbf{q}(t)\approx e^{-t}\mathbf{v}_1$. The state approaches the origin with its direction tending toward $\mathbf{v}_1$, even though both modes contribute to the initial response.
:::

In the mechanical application below, we will examine how the structure of the original second-order equations can simplify this calculation and allow us to find the displacement response using an $n\times n$ eigenvalue problem.



## Application to an undamped mechanical system

We now apply the state-space result to a mechanical system with no applied input and no damping. Its motion is determined by its initial displacement and velocity. Recall from {eq}`eq-ch7-general-2nd-order-dynamics` that the general second-order equations are

```{math}
M\ddot{\mathbf{x}}+C\dot{\mathbf{x}}+K\mathbf{x}=B\mathbf{u},
\qquad
\mathbf{x}\in\mathbb{R}^{n},
\quad
\mathbf{u}\in\mathbb{R}^{m}.
```

Setting $C=0$ and $\mathbf{u}=0$ gives

```{math}
M\ddot{\mathbf{x}}+K\mathbf{x}=0,
\qquad
\mathbf{x}(0)=\mathbf{x}_0,
\quad
\dot{\mathbf{x}}(0)=\dot{\mathbf{x}}_0.
```

For this discussion, assume that $M$ and $K$ are real, symmetric, and positive definite. These assumptions give positive mass and stiffness in every displacement direction and ensure that all natural frequencies are nonzero. The [linear algebra refresher](a06-linear-algebra.md) reviews these matrix properties.

```{margin} What about rigid-body motion?
A structure that can translate or rotate without deforming can have a zero natural frequency. Its stiffness matrix is then singular, so it requires additional care. Here we consider a system whose supports eliminate these rigid-body motions.
```

With $M$ invertible, the acceleration is $\ddot{\mathbf{x}}=-M^{-1}K\mathbf{x}$. Introducing the augmented state gives

```{math}
\mathbf{q}=\begin{bmatrix}\mathbf{x}\\\dot{\mathbf{x}}\end{bmatrix},
\qquad
\mathbf{q}_0=\begin{bmatrix}\mathbf{x}_0\\\dot{\mathbf{x}}_0\end{bmatrix}
\in\mathbb{R}^{2n},
```

and the first-order dynamics become

```{math}
:label: eq-ch8-undamped-state-space-dynamics
\dot{\mathbf{q}}
=\begin{bmatrix}\dot{\mathbf{x}}\\\ddot{\mathbf{x}}\end{bmatrix}
=\underbrace{\begin{bmatrix}0&I\\-M^{-1}K&0\end{bmatrix}}_{A}
\begin{bmatrix}\mathbf{x}\\\dot{\mathbf{x}}\end{bmatrix}.
```

The eigendecomposition developed above gives $\mathbf{q}(t)=\sum_{i=1}^{2n}\alpha_i e^{\lambda_i t}\mathbf{v}_i$. The first $n$ entries give the displacement, and the last $n$ entries give the velocity. For this mechanical model, the block structure of $A$ lets us obtain the modes from a smaller, $n\times n$ eigenvalue problem.

### Use the block structure to simplify the eigenvalue problem

Let $(\lambda,\mathbf{v})$ be an eigenvalue–eigenvector pair of $A$. Split the eigenvector into its displacement and velocity components,

```{math}
\mathbf{v}=\begin{bmatrix}\boldsymbol{\phi}\\\boldsymbol{\psi}\end{bmatrix},
\qquad
\boldsymbol{\phi},\boldsymbol{\psi}\in\mathbb{C}^{n}.
```

Then $A\mathbf{v}=\lambda\mathbf{v}$ becomes

```{math}
\begin{bmatrix}0&I\\-M^{-1}K&0\end{bmatrix}
\begin{bmatrix}\boldsymbol{\phi}\\\boldsymbol{\psi}\end{bmatrix}
=\lambda\begin{bmatrix}\boldsymbol{\phi}\\\boldsymbol{\psi}\end{bmatrix}.
```

Reading the two block rows separately gives

```{math}
\boldsymbol{\psi}=\lambda\boldsymbol{\phi},
\qquad
-M^{-1}K\boldsymbol{\phi}=\lambda\boldsymbol{\psi}
=\lambda^2\boldsymbol{\phi}.
```

Thus, the velocity component is determined by the displacement component. Substituting $\mu=-\lambda^2$ into the second equation gives

```{math}
M^{-1}K\boldsymbol{\phi}=\mu\boldsymbol{\phi},
```

an eigenvalue problem involving an $n\times n$ matrix. For symmetric, positive-definite $M$ and $K$, this problem has positive real eigenvalues $\mu_i$ and a complete basis of real displacement eigenvectors $\boldsymbol{\phi}_i$.

This reduces the eigenvalue calculation from a $2n\times2n$ problem to an $n\times n$ problem involving $M^{-1}K$. Each eigenpair $(\mu,\boldsymbol{\phi})$ of this smaller matrix lets us reconstruct two eigenpairs of the full state matrix $A$. First, use $\lambda^2=-\mu$ to find the two corresponding state-space eigenvalues. For each value of $\lambda$, compute the velocity component $\boldsymbol{\psi}=\lambda\boldsymbol{\phi}$ and stack it below the displacement component $\boldsymbol{\phi}$ to form the full eigenvector. We therefore recover all $2n$ state-space eigenpairs from the $n$ displacement eigenpairs.

Before we move one, let us define the following variable name, for reasons that will become apparent,

```{math}
\omega_i=\sqrt{\mu_i}.
```

The eigenvalue relation can then be written in either of the equivalent forms

```{math}
:label: eq-ch11-mechanical-eigenproblem
M^{-1}K\boldsymbol{\phi}_i=\omega_i^2\boldsymbol{\phi}_i,
\qquad
K\boldsymbol{\phi}_i=\omega_i^2M\boldsymbol{\phi}_i.
```

The second form is a **generalized eigenvalue problem**. Each eigenvector $\boldsymbol{\phi}_i$ is a **displacement mode shape**: its entries describe the relative displacements of the coordinates in that mode. The corresponding $\omega_i$ is its **natural angular frequency**, measured in rad/s. The eigenvalues of $M^{-1}K$ are the *squares* of these frequencies.

Since $\lambda^2=-\omega_i^2$, each displacement mode produces a pair of state-space eigenvalues and eigenvectors,

```{math}
\lambda_i^{\pm}=\pm i\omega_i,
\qquad
\mathbf{v}_i^{\pm}
=\begin{bmatrix}\boldsymbol{\phi}_i\\\pm i\omega_i\boldsymbol{\phi}_i\end{bmatrix}.
```

This accounts for all $2n$ state-space eigenvalues using $n$ displacement mode shapes. The purely imaginary eigenvalues describe oscillation without exponential growth or decay, consistent with the absence of damping in this model.

**In summary:** To construct the full state-space eigendecomposition, first solve $M^{-1}K\boldsymbol{\phi}=\omega^2\boldsymbol{\phi}$ for the $n$ displacement eigenpairs $(\omega_i^2,\boldsymbol{\phi}_i)$. Each eigenvalue $\omega_i^2$ gives two state-space eigenvalues, $\lambda_i^{\pm}=\pm i\omega_i$, through the relation $\lambda^2=-\omega_i^2$. For each choice of sign, form the corresponding state eigenvector by stacking the displacement component $\boldsymbol{\phi}_i$ above the velocity component $\lambda_i^{\pm}\boldsymbol{\phi}_i$. Thus, each displacement eigenpair generates a conjugate pair of state-space eigenpairs, giving all $2n$ eigenpairs of $A$ from the smaller $n\times n$ problem.

```{math}
\begin{align}
M^{-1}K\boldsymbol{\phi}=\omega^2\boldsymbol{\phi} & \quad \Rightarrow \quad (\omega_1^2, \boldsymbol{\phi}_1), \ldots, (\omega_n^2, \boldsymbol{\phi}_n)\\
A\mathbf{v}=\lambda\mathbf{v} & \quad \Rightarrow \quad (i\omega_1, \begin{bmatrix}\boldsymbol{\phi}_1\\ i\omega_1\boldsymbol{\phi}_1\end{bmatrix}), (-i\omega_1, \begin{bmatrix}\boldsymbol{\phi}_1\\ -i\omega_1\boldsymbol{\phi}_1\end{bmatrix}), \ldots, (i\omega_n, \begin{bmatrix}\boldsymbol{\phi}_n\\ i\omega_n\boldsymbol{\phi}_n\end{bmatrix}), (-i\omega_n, \begin{bmatrix}\boldsymbol{\phi}_n\\ -i\omega_n\boldsymbol{\phi}_n\end{bmatrix})\\
& \quad \Rightarrow \quad (i\omega_1, \mathbf{v}_i^+),  (-i\omega_1, \mathbf{v}_i^-), \ldots, (i\omega_n, \mathbf{v}_i^+),  (-i\omega_n, \mathbf{v}_i^-)
\end{align}
```

### Combine conjugate contributions to obtain real motion

We have recovered the $2n$ state-space eigenpairs from the smaller mechanical eigenvalue problem. We can now use them to construct the response to the initial displacement and velocity. Recall that

```{math}
\dot{\mathbf{q}}=A\mathbf{q},
\qquad
\mathbf{q}(0)=\mathbf{q}_0
\quad\Longrightarrow\quad
\mathbf{q}(t)=Ve^{Dt}V^{-1}\mathbf{q}_0.
```

The entries of $V^{-1}\mathbf{q}_0$ are the scalar coefficients multiplying the state eigenvectors. Denote the coefficients associated with $\mathbf{v}_i^+$ and $\mathbf{v}_i^-$ by $\alpha_i^+$ and $\alpha_i^-$, respectively. Grouping the response into conjugate eigenvalue pairs gives

```{math}
\mathbf{q}(t)=\sum_{i=1}^{n}
\left(\alpha_i^+e^{i\omega_i t}\mathbf{v}_i^+
+\alpha_i^-e^{-i\omega_i t}\mathbf{v}_i^-\right).
```

```{margin} Try proving the cancellation
Before reading on, try proving that the imaginary contributions from each conjugate pair cancel, leaving a real-valued response. Start from the real initial state and show that the paired modal coefficients must be complex conjugates.
```

This expression contains complex exponentials and complex eigenvectors, even though the original equations and initial conditions are real. The complex terms provide a convenient way to represent oscillation; their paired contributions combine to give real motion.

To see why, recall that our choice of real displacement mode shapes gives $\mathbf{v}_i^-=\overline{\mathbf{v}_i^+}$. At $t=0$, conjugating the eigenvector expansion of the real initial state and regrouping the terms gives

```{math}
\begin{aligned}
\mathbf{q}_0
&=\sum_{i=1}^{n}\left(\alpha_i^+\mathbf{v}_i^+
+\alpha_i^-\mathbf{v}_i^-\right)\\
&=\overline{\mathbf{q}_0}
=\sum_{i=1}^{n}\left(\overline{\alpha_i^-}\mathbf{v}_i^+
+\overline{\alpha_i^+}\mathbf{v}_i^-\right).
\end{aligned}
```

These are two expansions of the same vector in the same eigenvector basis. Because the eigenvectors are independent, the expansion coefficients are unique. Matching the coefficients therefore gives

```{math}
\alpha_i^-=\overline{\alpha_i^+}.
```

Now take the first $n$ entries of the state response to obtain the displacement. Both $\mathbf{v}_i^+$ and $\mathbf{v}_i^-$ have $\boldsymbol{\phi}_i$ as their displacement component, so

```{math}
\begin{aligned}
\mathbf{x}(t)
&=\sum_{i=1}^{n}\left(\alpha_i^+e^{i\omega_i t}
+\overline{\alpha_i^+}e^{-i\omega_i t}\right)\boldsymbol{\phi}_i\\
&=\sum_{i=1}^{n}2\operatorname{Re}\!\left(\alpha_i^+e^{i\omega_i t}\right)\boldsymbol{\phi}_i.
\end{aligned}
```

Using Euler's formula, $e^{i\omega_i t}=\cos(\omega_i t)+i\sin(\omega_i t)$, each paired coefficient becomes

```{math}
2\operatorname{Re}\!\left(\alpha_i^+e^{i\omega_i t}\right)
=2\operatorname{Re}(\alpha_i^+)\cos(\omega_i t)
-2\operatorname{Im}(\alpha_i^+)\sin(\omega_i t).
```

Defining the real coefficients $a_i=2\operatorname{Re}(\alpha_i^+)$ and $b_i=-2\operatorname{Im}(\alpha_i^+)$ gives the displacement response entirely in terms of real quantities:

```{math}
:label: eq-ch11-undamped-modal-response
\mathbf{x}(t)=\sum_{i=1}^{n}
\left(a_i\cos(\omega_i t)+b_i\sin(\omega_i t)\right)\boldsymbol{\phi}_i.
```

Differentiating gives the velocity,

```{math}
\dot{\mathbf{x}}(t)=\sum_{i=1}^{n}
\omega_i\left(-a_i\sin(\omega_i t)+b_i\cos(\omega_i t)\right)\boldsymbol{\phi}_i.
```

This is also the result obtained by combining the last $n$ entries of the paired state-space contributions. The displacement and velocity expressions together reconstruct the full state $\mathbf{q}(t)$.

The initial conditions determine the $2n$ real coefficients. Evaluating the expressions at $t=0$ gives

```{math}
\mathbf{x}_0=\sum_{i=1}^{n}a_i\boldsymbol{\phi}_i,
\qquad
\dot{\mathbf{x}}_0=\sum_{i=1}^{n}\omega_i b_i\boldsymbol{\phi}_i.
```

Collecting the mode shapes, frequencies, and coefficients into

```{math}
\Phi=\begin{bmatrix}\boldsymbol{\phi}_1&\cdots&\boldsymbol{\phi}_n\end{bmatrix},
\qquad
\Omega=\operatorname{diag}(\omega_1,\ldots,\omega_n),
\qquad
\mathbf{a}=\begin{bmatrix}a_1\\\vdots\\a_n\end{bmatrix},
\quad
\mathbf{b}=\begin{bmatrix}b_1\\\vdots\\b_n\end{bmatrix},
```

we obtain two $n$-dimensional linear systems,

```{math}
\Phi\mathbf{a}=\mathbf{x}_0,
\qquad
\Phi\Omega\mathbf{b}=\dot{\mathbf{x}}_0.
```

Solving these systems specifies the contribution of every mode. Each mode has a fixed displacement pattern $\boldsymbol{\phi}_i$ and oscillates at its natural frequency $\omega_i$; the coefficients $a_i$ and $b_i$ determine its amplitude and phase. The motion of one mass can therefore contain several natural frequencies when the initial conditions excite several modes.

The response now has $n$ modal terms, with two real coefficients per term. Grouping the $2n$ complex state-space contributions into conjugate pairs has preserved the full response while making its real, oscillatory structure explicit.

### Practical approach

The summarize the above. To find the displacement response of

```{math}
M\ddot{\mathbf{x}}+K\mathbf{x}=0,
\qquad
\mathbf{x}(0)=\mathbf{x}_0,
\quad
\dot{\mathbf{x}}(0)=\dot{\mathbf{x}}_0,
```

use the following steps. As above, assume that $M$ and $K$ are real, symmetric, and positive definite.

1. **Find the natural frequencies.** Solve

   ```{math}
   \det(K-\mu M)=0
   ```

   for the $n$ eigenvalues $\mu_i$, counting repeated roots. The natural angular frequencies are

   ```{math}
   \omega_i=\sqrt{\mu_i},
   \qquad i=1,\ldots,n.
   ```

2. **Find the displacement mode shapes.** For each eigenvalue, solve

   ```{math}
   (K-\mu_iM)\boldsymbol{\phi}_i=0
   ```

   for a nonzero vector $\boldsymbol{\phi}_i$. Use $n$ independent real mode shapes and collect them into

   ```{math}
   \Phi=\begin{bmatrix}\boldsymbol{\phi}_1&\cdots&\boldsymbol{\phi}_n\end{bmatrix},
   \qquad
   \Omega=\operatorname{diag}(\omega_1,\ldots,\omega_n).
   ```

   Keep the mode shapes and frequencies in the same order, and keep each mode shape's scaling consistent throughout the calculation.

3. **Determine the coefficients from the initial conditions.** Solve the two linear systems

   ```{math}
   \Phi\mathbf{a}=\mathbf{x}_0,
   \qquad
   \Phi\Omega\mathbf{b}=\dot{\mathbf{x}}_0,
   ```

   where $\mathbf{a}=[a_1,\ldots,a_n]^T$ and $\mathbf{b}=[b_1,\ldots,b_n]^T$. Equivalently,

   ```{math}
   \mathbf{a}=\Phi^{-1}\mathbf{x}_0,
   \qquad
   \mathbf{b}=\Omega^{-1}\Phi^{-1}\dot{\mathbf{x}}_0.
   ```

4. **Write the displacement response.** Substitute the frequencies, mode shapes, and coefficients into

   ```{math}
   \boxed{\mathbf{x}(t)=\sum_{i=1}^{n}
   \left(a_i\cos(\omega_i t)+b_i\sin(\omega_i t)\right)\boldsymbol{\phi}_i.}
   ```

   As a final check, evaluate $\mathbf{x}(0)$ and $\dot{\mathbf{x}}(0)$ to confirm that they match the given initial displacement and velocity.

## Physical interpretation of the modal response

The modal solution describes the motion as a sum of characteristic displacement patterns:

```{math}
\mathbf{x}(t)=\sum_{i=1}^{n}\eta_i(t)\boldsymbol{\phi}_i,
\qquad
\eta_i(t)=a_i\cos(\omega_i t)+b_i\sin(\omega_i t).
```

The scalar $\eta_i(t)$ is the **modal coordinate**. It tells us how much of mode shape $\boldsymbol{\phi}_i$ is present at time $t$. The vector $\eta_i(t)\boldsymbol{\phi}_i$ is that mode's contribution to the displacements of **all** the masses.

| Term | Physical interpretation |
| :--- | :--- |
| $\boldsymbol{\phi}_i$ | The relative displacement pattern of mode $i$. Entries with the same sign move in the same direction; entries with opposite signs move in opposite directions. Their magnitudes specify the relative amounts of displacement. |
| $\omega_i$ | The natural angular frequency of this mode. Its period is $T_i=2\pi/\omega_i$. |
| $a_i$ | The initial modal displacement, since $\eta_i(0)=a_i$. |
| $b_i$ | The initial modal velocity divided by the natural frequency, since $\dot{\eta}_i(0)=\omega_i b_i$. |
| $\eta_i(t)$ | A sinusoid with amplitude $\sqrt{a_i^2+b_i^2}$ and phase determined by $a_i$ and $b_i$. |

Within a single mode, all nonzero displacement components share the same frequency and maintain the ratios specified by the mode shape. In the full response, several such patterns can be present at once. In particular, the displacement of coordinate $j$ is

```{math}
x_j(t)=\sum_{i=1}^{n}\phi_{ji}\eta_i(t),
```

where $\phi_{ji}$ is entry $j$ of mode shape $\boldsymbol{\phi}_i$. A mode therefore describes a coordinated pattern of motion across the system. One mass can participate in several modes, and its resulting motion need not be a single sinusoid.

```{margin} Mode-shape scaling
Multiplying a mode shape by a nonzero constant and dividing its modal coordinate by the same constant leaves the physical displacement unchanged. Interpret the product $\eta_i(t)\boldsymbol{\phi}_i$, using a consistent normalization.
```

:::{admonition} Example: Two masses and the sum of two modes
:class: example

Consider two masses between fixed supports, joined by three springs as shown in {numref}`fig-ch11-two-mass-mode-shapes`. Each mass is $1$ kg, and each spring has stiffness $1$ N/m. There is no damping or applied input, and $x_1$ and $x_2$ measure displacement from equilibrium in the indicated positive direction. The equations are

```{math}
\underbrace{\begin{bmatrix}1&0\\0&1\end{bmatrix}}_{M}
\begin{bmatrix}\ddot{x}_1\\\ddot{x}_2\end{bmatrix}
+\underbrace{\begin{bmatrix}2&-1\\-1&2\end{bmatrix}}_{K}
\begin{bmatrix}x_1\\x_2\end{bmatrix}=0,
```

with matrix entries expressed in SI units. Solving the mechanical eigenvalue problem gives

| Mode | Natural angular frequency | Displacement mode shape | Motion within this mode |
| :--- | :--- | :--- | :--- |
| 1 | $\omega_1=1$ rad/s | $\boldsymbol{\phi}_1=[1,1]^T$ | The masses move together with equal displacements. |
| 2 | $\omega_2=\sqrt{3}$ rad/s | $\boldsymbol{\phi}_2=[1,-1]^T$ | The masses have equal and opposite displacements. |

In mode 1, the connecting spring does not change length because $x_2-x_1=0$. In mode 2, that spring stretches or compresses as the masses move in opposite directions. The additional restoring effect gives mode 2 its higher natural frequency.

```{figure} figs/modal-two-mass-mode-shapes.svg
:name: fig-ch11-two-mass-mode-shapes
:alt: Two equal masses are connected in a chain by three equal springs between fixed walls. Positive displacement arrows point right. Mode one has both masses moving together; mode two has the masses moving in opposite directions.
:width: 100%
:align: center

The two-mass system and its displacement mode shapes. The mode arrows show relative displacements when the modal coordinate is positive. When that coordinate changes sign, both arrows reverse.
```

Pull the first mass $0.1$ m to the right, leave the second at equilibrium, and release both from rest:

```{math}
\mathbf{x}_0=\begin{bmatrix}0.1\\0\end{bmatrix}\ \mathrm{m},
\qquad
\dot{\mathbf{x}}_0=\begin{bmatrix}0\\0\end{bmatrix}\ \mathrm{m/s}.
```

The initial displacement is a combination of both mode shapes,

```{math}
\begin{bmatrix}0.1\\0\end{bmatrix}
=0.05\begin{bmatrix}1\\1\end{bmatrix}
+0.05\begin{bmatrix}1\\-1\end{bmatrix}.
```

Thus $a_1=a_2=0.05$ m for these dimensionless mode shapes. The zero initial velocity gives $b_1=b_2=0$. The response is

```{math}
\mathbf{x}(t)
=\underbrace{0.05\cos(\omega_1t)\begin{bmatrix}1\\1\end{bmatrix}}_{\text{Mode 1 contribution}}
+\underbrace{0.05\cos(\omega_2t)\begin{bmatrix}1\\-1\end{bmatrix}}_{\text{Mode 2 contribution}},
```

where the displacements are in meters. Reading the two components separately gives

```{math}
\begin{aligned}
x_1(t)&=0.05\cos(\omega_1t)+0.05\cos(\omega_2t),\\
x_2(t)&=0.05\cos(\omega_1t)-0.05\cos(\omega_2t).
\end{aligned}
```

In {numref}`fig-ch11-modal-superposition`, each blue curve is the sum of the two modal contributions at that same time. Mode 1 contributes equally to the two masses; mode 2 contributes with opposite signs. At $t=0$, the contributions add to $0.1$ m for mass 1 and cancel for mass 2. As the modes evolve at different frequencies, their contributions no longer cancel at mass 2, so that mass begins to move even though it started at equilibrium.

```{figure} figs/modal-two-mass-superposition.svg
:name: fig-ch11-modal-superposition
:alt: Two displacement plots show the contributions of mode one and mode two and their pointwise sum for each mass. At time zero the modal contributions add for mass one and cancel for mass two. The two modes oscillate at different frequencies.
:width: 100%
:align: center

Modal contributions and total displacement for each mass. The dashed and dash-dot curves show the individual modal contributions; the solid blue curve shows their sum. Both modes persist because the system is undamped.
```

The initial displacement of mass 2 is zero, but **both modes are excited**. Mode participation is determined by the decomposition of the entire initial state into modal coordinates.

We can also visualize the displacement vector directly by plotting $x_2(t)$ against $x_1(t)$. Each point in this **displacement plane** represents the positions of both masses at the same instant. As time increases, the point traces out a trajectory, with arrows indicating the direction of travel.

The mode shapes define two directions in this plane:

- $\boldsymbol{\phi}_1=[1,1]^T$ lies along $x_2=x_1$, where the masses have equal displacements.
- $\boldsymbol{\phi}_2=[1,-1]^T$ lies along $x_2=-x_1$, where the masses have equal and opposite displacements.

If only one mode were excited, the displacement vector would move back and forth along that mode-shape direction. With both modes present, it is the sum of two vectors that oscillate along their respective directions:

```{math}
\mathbf{x}(t)=\eta_1(t)\boldsymbol{\phi}_1+\eta_2(t)\boldsymbol{\phi}_2,
\qquad
\eta_1(t)=0.05\cos(t),
\quad
\eta_2(t)=0.05\cos(\sqrt{3}\,t),
```

where time is in seconds and the modal coordinates are in meters. The left panel of {numref}`fig-ch11-modal-phase-portraits` shows the resulting trajectory relative to the two eigenvector directions. The right panel shows the vector addition at $t=2$ s, when

```{math}
\eta_1(2)\approx-0.02081\ \mathrm{m},
\qquad
\eta_2(2)\approx-0.04742\ \mathrm{m}.
```

Thus,

```{math}
\mathbf{x}(2)
\approx-0.02081\begin{bmatrix}1\\1\end{bmatrix}
-0.04742\begin{bmatrix}1\\-1\end{bmatrix}
=\begin{bmatrix}-0.06823\\0.02661\end{bmatrix}\ \mathrm{m}.
```

Both modal coordinates are negative at this instant, so each contribution points opposite to its positive eigenvector direction. Their vector sum gives the displacement of the two masses.

```{figure} figs/modal-two-mass-phase-portraits.svg
:name: fig-ch11-modal-phase-portraits
:alt: The left panel shows the displacement trajectory in the x1-x2 plane, with arrows showing increasing time and the two eigenvector directions. The right panel shows two modal displacement vectors and their parallelogram sum at two seconds.
:width: 100%
:align: center

Displacement trajectory relative to the mode shapes. Left: the blue curve traces $\mathbf{x}(t)$ for $0\le t\le16$ s; colored arrows mark the positive eigenvector directions. The filled dot marks $t=0$, and the open dot marks $t=16$ s. Right: the modal contributions at $t=2$ s add to give the blue displacement vector; dotted segments complete the parallelogram.
```

Although the total motion in the left panel of {numref}`fig-ch11-modal-phase-portraits` looks complicated, its individual modal contributions are simple. Each contribution $\eta_i(t)\boldsymbol{\phi}_i$ oscillates back and forth along a fixed mode-shape direction $\boldsymbol{\phi}_i$ at a single natural frequency $\omega_i$. The intricate trajectory results from adding these simple oscillations. Modal decomposition lets us understand the coupled motion by examining each of these independent contributions separately.

A useful analogy is learning to dance. You might first practice a side step, a shoulder movement, and an arm movement separately. Each move is simple on its own, but performing them together can produce a dance that looks much more complicated. Modal decomposition offers a similar perspective: it helps us recognize the simple patterns of motion that combine to produce the full response.

At $t=0$, the two modal contributions add to give $\mathbf{x}(0)=[0.1,0]^T$ m. As they change at different frequencies, the total displacement vector changes both length and direction, producing a curved trajectory. Because $\omega_2/\omega_1=\sqrt{3}$ is irrational, the modes have no common period, so the full response does not repeat exactly. Nevertheless, the trajectory remains bounded because both modal coordinates have fixed amplitudes.

The displacement plane shows only part of the full state $[x_1,x_2,\dot{x}_1,\dot{x}_2]^T$. A crossing of the trajectory can correspond to the same displacements with different velocities; it need not mean that the full state has repeated.

If the same system were instead released from $\mathbf{x}_0=0.1[1,1]^T$ m with zero initial velocity, only mode 1 would be excited, and both masses would move together at $\omega_1$. Releasing it from $\mathbf{x}_0=0.1[1,-1]^T$ m would excite only mode 2. These cases illustrate how the initial displacement pattern selects the modes that appear in the response.
:::

## Knowledge check

````{exercise} Knowledge check
:label: ch11-modal-knowledge-check

1. What condition on the eigenvectors of an $N\times N$ matrix $A$ allows us to write $A=VDV^{-1}$? Explain why the change of coordinates $\mathbf{z}=V^{-1}\mathbf{q}$ turns $\dot{\mathbf{q}}=A\mathbf{q}$ into independent scalar equations. Does this change the underlying system?

2. In the two-state initial-value example, the eigenpairs are

   ```{math}
   \lambda_1=-1,\quad\mathbf{v}_1=\begin{bmatrix}1\\2\end{bmatrix},
   \qquad
   \lambda_2=-2,\quad\mathbf{v}_2=\begin{bmatrix}1\\1\end{bmatrix}.
   ```

   If the initial state is instead $\mathbf{q}_0=[2,1]^T$, find $\alpha_1$ and $\alpha_2$ and write $\mathbf{q}(t)$. Which contribution decays more slowly? What would $\alpha_i=0$ tell us about mode $i$?

3. An undamped mechanical system has $n$ degrees of freedom. What are the sizes of the augmented state matrix $A$ and the matrix $M^{-1}K$? How does the relation $\boldsymbol{\psi}=\lambda\boldsymbol{\phi}$ allow us to reconstruct a full state eigenvector from its displacement component? Explain how $n$ displacement eigenpairs give $2n$ state-space eigenpairs under the assumptions used in this chapter.

4. An eigenvalue of $M^{-1}K$ is $\mu=9\ \mathrm{s}^{-2}$. Find the corresponding natural angular frequency, oscillation period, and pair of state-space eigenvalues. Why is $\mu$ itself not the natural angular frequency?

5. Suppose $\mathbf{q}_0$ is real and the state eigenvectors are paired so that $\mathbf{v}_i^-=\overline{\mathbf{v}_i^+}$. Explain why their coefficients must satisfy $\alpha_i^-=\overline{\alpha_i^+}$. How does this ensure that their combined contribution to $\mathbf{q}(t)$ is real? Use uniqueness of the eigenvector expansion in your argument.

6. For $\eta_i(t)=a_i\cos(\omega_it)+b_i\sin(\omega_it)$, what are $\eta_i(0)$ and $\dot{\eta}_i(0)$? Write the two matrix equations that determine all $a_i$ and $b_i$ from the initial displacement and velocity. Does $a_i=0$ alone mean that mode $i$ is absent?

7. A displacement mode shape is $\boldsymbol{\phi}=[-1,2,0]^T$. Describe the relative motion of the three coordinates within this mode. If we replace this mode shape with $2\boldsymbol{\phi}$, how must its coefficients $a$ and $b$ change to preserve the physical response?

8. For the two-mass example, $\boldsymbol{\phi}_1=[1,1]^T$, $\boldsymbol{\phi}_2=[1,-1]^T$, $\omega_1=1$ rad/s, and $\omega_2=\sqrt{3}$ rad/s. Suppose

   ```{math}
   \mathbf{x}_0=\begin{bmatrix}0\\0\end{bmatrix}\ \mathrm{m},
   \qquad
   \dot{\mathbf{x}}_0=0.1\begin{bmatrix}1\\-1\end{bmatrix}\ \mathrm{m/s}.
   ```

   Which mode is excited? Find the displacement response and identify the line along which it moves in the $x_1$–$x_2$ plane.

9. Return to the release from $\mathbf{x}_0=[0.1,0]^T$ m with zero initial velocity. Which modes are excited, and what are their coefficients? Explain why mass 2 moves even though both its initial displacement and velocity are zero. Why does the combined displacement trajectory curve rather than remain on one mode-shape line?

10. Does a crossing of the trajectory in the $x_1$–$x_2$ plane mean that the full state has repeated? In the same example, why does the total response not repeat exactly even though each modal contribution is periodic?
````

:::{admonition} Solutions: Knowledge check
:class: dropdown

1. **$A$ must have $N$ independent eigenvectors.** Their columns form the invertible matrix $V$. The transformed dynamics are $\dot{\mathbf{z}}=V^{-1}AV\mathbf{z}=D\mathbf{z}$. Because $D$ is diagonal, each equation is $\dot z_i=\lambda_i z_i$. This describes the same system in a different basis.

2. **The coefficients are $\alpha_1=-1$ and $\alpha_2=3$.** Solving $\mathbf{q}_0=\alpha_1\mathbf{v}_1+\alpha_2\mathbf{v}_2$ gives

   ```{math}
   \mathbf{q}(t)=-e^{-t}\begin{bmatrix}1\\2\end{bmatrix}
   +3e^{-2t}\begin{bmatrix}1\\1\end{bmatrix}.
   ```

   The contribution associated with $\lambda_1=-1$ decays more slowly. A negative coefficient reverses its direction relative to the chosen eigenvector. A zero coefficient means that the corresponding mode is absent from this initial-state response.

3. **$A$ is $2n\times2n$, while $M^{-1}K$ is $n\times n$.** The displacement eigenvalue problem gives $(\omega_i^2,\boldsymbol{\phi}_i)$. Each such pair yields

   ```{math}
   \lambda_i^{\pm}=\pm i\omega_i,
   \qquad
   \mathbf{v}_i^{\pm}=\begin{bmatrix}\boldsymbol{\phi}_i\\\lambda_i^{\pm}\boldsymbol{\phi}_i\end{bmatrix}.
   ```

   The velocity block follows from $\boldsymbol{\psi}=\lambda\boldsymbol{\phi}$. Thus, the $n$ independent displacement modes yield $2n$ independent state eigenvectors, including pairs for any repeated natural frequencies.

4. **$\omega=\sqrt{\mu}=3$ rad/s, $T=2\pi/3$ s, and $\lambda^{\pm}=\pm3i\ \mathrm{s}^{-1}$.** The mechanical eigenvalue is $\mu=\omega^2$, so its positive square root is the natural angular frequency.

5. **Conjugating the real initial state gives a second expansion in the same basis.** The original expansion has coefficients $\alpha_i^+$ on $\mathbf{v}_i^+$ and $\alpha_i^-$ on $\mathbf{v}_i^-$. After conjugating and regrouping, these coefficients become $\overline{\alpha_i^-}$ and $\overline{\alpha_i^+}$. Independence of the eigenvectors makes the coefficients unique, so $\alpha_i^-=\overline{\alpha_i^+}$. Their time-dependent contributions then satisfy

   ```{math}
   \alpha_i^+e^{i\omega_it}\mathbf{v}_i^+
   +\alpha_i^-e^{-i\omega_it}\mathbf{v}_i^-
   =2\operatorname{Re}\!\left(\alpha_i^+e^{i\omega_it}\mathbf{v}_i^+\right),
   ```

   which is real.

6. **$\eta_i(0)=a_i$ and $\dot{\eta}_i(0)=\omega_i b_i$.** With mode-shape matrix $\Phi$ and frequency matrix $\Omega$, the initial conditions give

   ```{math}
   \Phi\mathbf{a}=\mathbf{x}_0,
   \qquad
   \Phi\Omega\mathbf{b}=\dot{\mathbf{x}}_0.
   ```

   A mode is absent only when both $a_i=0$ and $b_i=0$. Zero initial modal displacement can still be accompanied by nonzero initial modal velocity.

7. **Coordinates 1 and 2 move in opposite directions, with coordinate 2 having twice the displacement magnitude of coordinate 1.** Coordinate 3 has no displacement contribution from this mode, although other modes may move it. Replacing $\boldsymbol{\phi}$ with $2\boldsymbol{\phi}$ requires replacing $a$ and $b$ with $a/2$ and $b/2$.

8. **Only mode 2 is excited.** The coefficients are $a_1=a_2=b_1=0$ and $b_2=0.1/\sqrt{3}$ m. Hence,

   ```{math}
   \mathbf{x}(t)=\frac{0.1\ \mathrm{m/s}}{\omega_2}
   \sin(\omega_2t)\begin{bmatrix}1\\-1\end{bmatrix}.
   ```

   The displacement moves back and forth along $x_2=-x_1$, the direction of $\boldsymbol{\phi}_2$.

9. **Both modes are excited, with $a_1=a_2=0.05$ m and $b_1=b_2=0$.** At $t=0$, their displacement contributions cancel at mass 2 and add at mass 1. The contributions subsequently change at different frequencies, so the cancellation does not persist. Physically, the connecting spring transmits a force from the displaced first mass to the second. The total displacement vector changes direction as the two modal coordinates vary, producing the curved trajectory.

10. **A displacement-plane crossing does not establish repetition of the full state.** The two velocities may differ at the crossing. Each modal contribution in this example is periodic, but their frequency ratio is $\sqrt{3}$, so they have no common period. With both modes excited, their sum does not repeat exactly.
:::
