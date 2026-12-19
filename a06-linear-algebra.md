(linear-algebra-reference)=
# Linear algebra refresher

Vectors and matrices let us describe many coupled variables with one equation. This appendix reviews the linear algebra used in [multiple degrees of freedom systems](10-multiple-degrees-of-freedom-systems.md) and [modal decomposition](11-modal-decomposition.md), from checking matrix dimensions to interpreting the matrix exponential. The main connection to keep in mind is

```{math}
\dot{\mathbf{q}}=A\mathbf{q}
\quad\Longrightarrow\quad
\mathbf{q}(t)=e^{At}\mathbf{q}(0).
```

Eigenvalues and eigenvectors help us understand the structure of this response. We use $N$ for the number of state variables and $n$ for the number of mechanical degrees of freedom. For a second-order mechanical system whose state contains positions and velocities, $N=2n$.

## Vectors, matrices, and dimensions

A **column vector** collects scalar components into one object. A matrix collects entries into rows and columns:

```{math}
\mathbf{q}=\begin{bmatrix}q_1\\\vdots\\q_N\end{bmatrix}
\in\mathbb{R}^{N},
\qquad
A=\begin{bmatrix}
a_{11}&\cdots&a_{1N}\\
\vdots&\ddots&\vdots\\
a_{N1}&\cdots&a_{NN}
\end{bmatrix}
\in\mathbb{R}^{N\times N}.
```

The first dimension is the number of rows, and the second is the number of columns. For a state-space model with $N$ states, $m$ inputs, and $p$ outputs,

```{math}
\dot{\mathbf{q}}=A\mathbf{q}+B\mathbf{u},
\qquad
\mathbf{y}=C\mathbf{q}+D\mathbf{u},
```

the dimensions must be

| Object | Size |
| :--- | :--- |
| $\mathbf{q}$ and $\dot{\mathbf{q}}$ | $N\times1$ |
| $\mathbf{u}$ | $m\times1$ |
| $\mathbf{y}$ | $p\times1$ |
| $A$ | $N\times N$ |
| $B$ | $N\times m$ |
| $C$ | $p\times N$ |
| $D$ | $p\times m$ |

Matrix addition requires matching sizes. Matrix multiplication requires matching **inner dimensions**: if $P$ is $r\times k$ and $Q$ is $k\times s$, then $PQ$ is $r\times s$.

### Matrix multiplication and coupling

The $i$th component of $A\mathbf{q}$ is a sum,

```{math}
(A\mathbf{q})_i=\sum_{j=1}^{N}a_{ij}q_j.
```

Thus, $\dot{\mathbf{q}}=A\mathbf{q}$ represents $N$ scalar equations. An off-diagonal entry $a_{ij}$, with $i\ne j$, allows the rate of change of $q_i$ to depend on $q_j$. This is how coupling appears in a state matrix. If $A$ is diagonal, the equations are decoupled in those coordinates.

Matrix multiplication is associative and distributes over addition, but it is generally **not commutative**:

```{math}
(PQ)R=P(QR),
\qquad P(Q+R)=PQ+PR,
\qquad PQ\ne QP\ \text{in general}.
```

For example,

```{math}
P=\begin{bmatrix}0&1\\0&0\end{bmatrix},
\qquad Q=\begin{bmatrix}0&0\\1&0\end{bmatrix}
\quad\Longrightarrow\quad
PQ=\begin{bmatrix}1&0\\0&0\end{bmatrix},
\quad QP=\begin{bmatrix}0&0\\0&1\end{bmatrix}.
```

Keep the order of matrix factors when rearranging an expression.

### Transposes, inner products, and lengths

The **transpose** $P^T$ interchanges rows and columns. In particular,

```{math}
(PQ)^T=Q^TP^T.
```

For real vectors, the inner product $\mathbf{v}^T\mathbf{w}$ is a scalar, and the Euclidean length is $\|\mathbf{v}\|=\sqrt{\mathbf{v}^T\mathbf{v}}$. Nonzero vectors are **orthogonal** if their inner product is zero. A set is **orthonormal** if its vectors are mutually orthogonal and each has length one.

Eigenvectors may be complex even when a system matrix is real. For complex vectors, use the **conjugate transpose**, $\mathbf{v}^*=\overline{\mathbf{v}}^{\,T}$, in the inner product: $\mathbf{v}^*\mathbf{w}$. Their length is $\sqrt{\mathbf{v}^*\mathbf{v}}$. See the [complex numbers appendix](a03-complex-numbers.md) for a refresher on conjugates.

## Identity matrices, inverses, and determinants

The **identity matrix** $I_N$ has ones on its diagonal and zeros elsewhere. It satisfies $I_N\mathbf{q}=\mathbf{q}$ and $I_NA=AI_N=A$. We usually write $I$ when its size is clear. A zero matrix, written $0$, has all entries equal to zero; its dimensions depend on the surrounding expression.

A square matrix $P$ is **invertible**, or **nonsingular**, if a matrix $P^{-1}$ exists such that

```{math}
P^{-1}P=PP^{-1}=I.
```

To solve $P\mathbf{q}=\mathbf{b}$, multiply on the left by $P^{-1}$:

```{math}
\mathbf{q}=P^{-1}\mathbf{b}.
```

There is no general operation of dividing by a matrix. The side on which we apply the inverse matters. For invertible square matrices,

```{math}
(PQ)^{-1}=Q^{-1}P^{-1}.
```

The **determinant** is a scalar associated with a square matrix. For a $2\times2$ matrix,

```{math}
\det\begin{bmatrix}a&b\\c&d\end{bmatrix}=ad-bc,
\qquad
\begin{bmatrix}a&b\\c&d\end{bmatrix}^{-1}
=\frac{1}{ad-bc}\begin{bmatrix}d&-b\\-c&a\end{bmatrix},
```

where the inverse formula requires $ad-bc\ne0$. In any dimension, a square matrix is invertible exactly when its determinant is nonzero. Useful determinant properties include

```{math}
\det(PQ)=\det(P)\det(Q),
\qquad
\det(P^T)=\det(P).
```

For a diagonal or triangular matrix, the determinant is the product of its diagonal entries. In numerical calculations, solve $P\mathbf{q}=\mathbf{b}$ with a linear-system solver rather than explicitly forming $P^{-1}$; the inverse notation remains useful in derivations.

## Linear independence, bases, and changes of coordinates

Vectors $\mathbf{v}_1,\ldots,\mathbf{v}_N$ are **linearly independent** if

```{math}
\alpha_1\mathbf{v}_1+\cdots+\alpha_N\mathbf{v}_N=0
```

holds only when every coefficient $\alpha_i$ is zero. The **rank** of a matrix is the number of independent columns. A square $N\times N$ matrix has an inverse when its rank is $N$.

A set of $N$ independent vectors in $\mathbb{R}^N$ forms a **basis**: every vector in that space has a unique expansion in those basis vectors. Collect them into the columns of $V$:

```{math}
V=\begin{bmatrix}\mathbf{v}_1&\cdots&\mathbf{v}_N\end{bmatrix},
\qquad
\mathbf{q}=V\mathbf{z}
=\sum_{i=1}^{N}z_i\mathbf{v}_i,
\qquad
\mathbf{z}=V^{-1}\mathbf{q}.
```

The vectors $\mathbf{q}$ and $\mathbf{z}$ describe the same state using different coordinates. The entries of $\mathbf{z}$ are the coefficients in the new basis. They are generally found using $V^{-1}$, not by taking ordinary inner products with the columns of $V$. If $V$ is real and orthonormal, then $V^{-1}=V^T$, and the coefficients simplify to $z_i=\mathbf{v}_i^T\mathbf{q}$.

For constant $V$, substituting $\mathbf{q}=V\mathbf{z}$ into the dynamics gives

```{math}
V\dot{\mathbf{z}}=AV\mathbf{z}
\quad\Longrightarrow\quad
\dot{\mathbf{z}}=(V^{-1}AV)\mathbf{z}.
```

The matrices $A$ and $V^{-1}AV$ are **similar**. They describe the same linear dynamics in different bases and have the same eigenvalues.

## Block matrices and state augmentation

A **block matrix** groups entries into smaller matrices. Block multiplication follows the usual row-by-column rule, with the order of factors preserved and their dimensions compatible.

For a mechanical system with $n$ degrees of freedom,

```{math}
M\ddot{\mathbf{x}}+C\dot{\mathbf{x}}+K\mathbf{x}=B\mathbf{u},
```

let $M,C,K\in\mathbb{R}^{n\times n}$ and $B\in\mathbb{R}^{n\times m}$, with $M$ invertible. The augmented state and its dynamics are

```{math}
\mathbf{q}=\begin{bmatrix}\mathbf{x}\\\dot{\mathbf{x}}\end{bmatrix},
\qquad
\dot{\mathbf{q}}=
\underbrace{\begin{bmatrix}0&I\\-M^{-1}K&-M^{-1}C\end{bmatrix}}_{A_q}
\begin{bmatrix}\mathbf{x}\\\dot{\mathbf{x}}\end{bmatrix}
+\underbrace{\begin{bmatrix}0\\M^{-1}B\end{bmatrix}}_{B_q}\mathbf{u}.
```

Each block of $A_q$ is $n\times n$, so $A_q$ is $2n\times2n$. Each block of $B_q$ is $n\times m$, so $B_q$ is $2n\times m$. The top block row gives $\dot{\mathbf{x}}=\dot{\mathbf{x}}$; the bottom block row gives the acceleration equation obtained by solving the original equation for $\ddot{\mathbf{x}}$. Here $C$ is the damping matrix and $B$ is the mechanical input matrix.

## Eigenvalues and eigenvectors

An **eigenvector** of a square matrix $A$ is a nonzero vector $\mathbf{v}$ satisfying

```{math}
A\mathbf{v}=\lambda\mathbf{v}.
```

The scalar $\lambda$ is its **eigenvalue**. Applying $A$ to this vector is equivalent to multiplying it by one scalar. Rearranging gives

```{math}
(\lambda I-A)\mathbf{v}=0.
```

A nonzero solution exists only when $\lambda I-A$ is singular. Therefore, the eigenvalues are the roots of the **characteristic equation**

```{math}
\det(\lambda I-A)=0.
```

This is the same polynomial equation as $\det(sI-A)=0$ in the state-space chapter. Its degree is $N$, so an $N\times N$ matrix has $N$ eigenvalues over $\mathbb{C}$, counting repeated roots. To find an eigenvector for a particular root, solve $(A-\lambda I)\mathbf{v}=0$ for a nonzero vector. Multiplying an eigenvector by any nonzero scalar gives another eigenvector for the same eigenvalue.

For real $A$, nonreal eigenvalues and eigenvectors occur in conjugate pairs: if $A\mathbf{v}=\lambda\mathbf{v}$, then $A\overline{\mathbf{v}}=\overline{\lambda}\,\overline{\mathbf{v}}$.

### Eigendecomposition and decoupling

If $A$ has $N$ independent eigenvectors, it is **diagonalizable**. Collecting the eigenvector equations gives

```{math}
AV=V\Lambda,
\qquad
\Lambda=\operatorname{diag}(\lambda_1,\ldots,\lambda_N),
\qquad
A=V\Lambda V^{-1}.
```

The diagonal matrix $\Lambda$ plays the same role as $D$ in the modal decomposition chapter. Using $\mathbf{z}=V^{-1}\mathbf{q}$ gives

```{math}
\dot{\mathbf{z}}=\Lambda\mathbf{z},
\qquad
\dot z_i=\lambda_i z_i.
```

Each transformed coordinate evolves independently. Distinct eigenvalues guarantee independent eigenvectors and hence diagonalizability. Repeated eigenvalues require more care: a matrix with repeated eigenvalues may or may not have enough independent eigenvectors. For example, $\begin{bmatrix}-1&1\\0&-1\end{bmatrix}$ has only one independent eigenvector, whereas $-I_2$ has two. Both have the repeated eigenvalue $-1$.

### Symmetric matrices and the mechanical eigenvalue problem

A real matrix $S$ is **symmetric** if $S^T=S$. Such a matrix has real eigenvalues and a complete orthonormal eigenvector basis, so $S=Q\Lambda Q^T$ with $Q^TQ=I$.

A symmetric matrix is **positive definite** if $\mathbf{w}^TS\mathbf{w}>0$ for every nonzero real vector $\mathbf{w}$. Its eigenvalues are then positive. For a mechanical model, these quadratic forms are related to kinetic and elastic potential energy:

```{math}
T=\tfrac12\dot{\mathbf{x}}^TM\dot{\mathbf{x}},
\qquad
U=\tfrac12\mathbf{x}^TK\mathbf{x}.
```

For the undamped equation $M\ddot{\mathbf{x}}+K\mathbf{x}=0$, a trial motion $\mathbf{x}(t)=\boldsymbol{\phi}e^{i\omega t}$ gives the **generalized eigenvalue problem**

```{math}
K\boldsymbol{\phi}=\omega^2M\boldsymbol{\phi}
\quad\Longleftrightarrow\quad
M^{-1}K\boldsymbol{\phi}=\omega^2\boldsymbol{\phi}.
```

If $M$ and $K$ are real, symmetric, and positive definite, the generalized eigenvalues $\mu_i=\omega_i^2$ are positive and the natural angular frequencies are $\omega_i=\sqrt{\mu_i}$. The eigenvectors $\boldsymbol{\phi}_i$ describe displacement mode shapes. Although $M^{-1}K$ is generally not symmetric, these modes can be chosen **orthonormal with respect to the mass matrix**:

```{math}
\boldsymbol{\phi}_i^TM\boldsymbol{\phi}_j
=\begin{cases}1,&i=j,\\0,&i\ne j.\end{cases}
```

This differs from ordinary Euclidean orthogonality. The corresponding state-space eigenvalues are $\lambda=\pm i\omega_i$. If the structure has unconstrained rigid-body motions, $K$ can instead be positive semidefinite and zero natural frequencies can occur; the positive-definite assumption excludes those motions.

## The matrix exponential

For a constant square matrix $A$, define the **matrix exponential** by the convergent series

```{math}
:label: eq-appendix-matrix-exponential
e^{At}=\sum_{k=0}^{\infty}\frac{A^kt^k}{k!}
=I+At+\frac{A^2t^2}{2!}+\frac{A^3t^3}{3!}+\cdots,
\qquad A^0=I.
```

The result is an $N\times N$ matrix. The powers are matrix products, so this operation differs from taking the exponential of each entry. In particular, $e^{0}=I$, where $0$ denotes the zero matrix. For a diagonal matrix, the series simplifies to

```{math}
e^{\Lambda t}=\operatorname{diag}(e^{\lambda_1t},\ldots,e^{\lambda_Nt}).
```

The series definition applies even when $A$ is singular or cannot be diagonalized.

### Why it solves the state equation

Differentiating the series term by term gives

```{math}
\begin{aligned}
\frac{d}{dt}e^{At}
&=A+A^2t+\frac{A^3t^2}{2!}+\cdots\\
&=Ae^{At}=e^{At}A.
\end{aligned}
```

Together with $e^{A0}=I$, this shows that

```{math}
\mathbf{q}(t)=e^{At}\mathbf{q}_0
```

satisfies both $\dot{\mathbf{q}}=A\mathbf{q}$ and $\mathbf{q}(0)=\mathbf{q}_0$. The matrix $\Phi(t)=e^{At}$ is the **state-transition matrix**. Column $j$ of $\Phi(t)$ is the response to a unit initial value in state component $j$, with every other initial component zero.

### Properties used in this book

For constant $A$ and real times $t$ and $\tau$, the following identities hold:

| Property | Identity and meaning |
| :--- | :--- |
| Initial value | $e^{A0}=I$. At the initial time, the state is unchanged. |
| Successive time intervals | $e^{At}e^{A\tau}=e^{A(t+\tau)}$. Propagating twice is equivalent to propagating over the combined interval. |
| Inverse | $(e^{At})^{-1}=e^{-At}$. The exponential is invertible even if $A$ is singular. |
| Derivative | $\dfrac{d}{dt}e^{At}=Ae^{At}=e^{At}A$. The matrix commutes with its own exponential. |
| Transpose | $(e^{At})^T=e^{A^Tt}$. |
| Change of basis | If $A=VHV^{-1}$, then $e^{At}=Ve^{Ht}V^{-1}$. |
| Action on an eigenvector | If $A\mathbf{v}=\lambda\mathbf{v}$, then $e^{At}\mathbf{v}=e^{\lambda t}\mathbf{v}$. |

The familiar scalar rule for the exponential of a sum requires care. For square matrices of the same size, **if $AB=BA$**, then

```{math}
e^{(A+B)t}=e^{At}e^{Bt}.
```

This identity generally fails when $A$ and $B$ do not commute. The successive-time identity in the table always holds because $At$ and $A\tau$ commute.

### Computing the exponential using eigendecomposition

If $A=V\Lambda V^{-1}$, then $A^k=V\Lambda^kV^{-1}$. Substituting into the series gives

```{math}
e^{At}=V\left(I+\Lambda t+\frac{\Lambda^2t^2}{2!}+\cdots\right)V^{-1}
=Ve^{\Lambda t}V^{-1}.
```

Consequently,

```{math}
\mathbf{q}(t)=\sum_{i=1}^{N}\alpha_i e^{\lambda_i t}\mathbf{v}_i,
\qquad
\begin{bmatrix}\alpha_1&\cdots&\alpha_N\end{bmatrix}^{T}=V^{-1}\mathbf{q}_0.
```

This is the modal expansion of the initial-state response. Eigenvalues determine time dependence; eigenvectors and the initial state determine how those contributions appear in each state variable.

:::{admonition} Example: Two coupled states
:class: example

Consider

```{math}
A=\begin{bmatrix}-2&1\\1&-2\end{bmatrix},
\qquad
\mathbf{q}_0=\begin{bmatrix}1\\0\end{bmatrix}.
```

The eigenvalues and one choice of eigenvectors give

```{math}
V=\begin{bmatrix}1&1\\1&-1\end{bmatrix},
\qquad
\Lambda=\begin{bmatrix}-1&0\\0&-3\end{bmatrix},
\qquad
V^{-1}=\tfrac12\begin{bmatrix}1&1\\1&-1\end{bmatrix}.
```

Therefore,

```{math}
e^{At}=\frac12\begin{bmatrix}
e^{-t}+e^{-3t}&e^{-t}-e^{-3t}\\
e^{-t}-e^{-3t}&e^{-t}+e^{-3t}
\end{bmatrix},
```

and

```{math}
\mathbf{q}(t)
=\frac12e^{-t}\begin{bmatrix}1\\1\end{bmatrix}
+\frac12e^{-3t}\begin{bmatrix}1\\-1\end{bmatrix}.
```

Both contributions decay. The first has equal components, while the second has opposite components. Although only the first state is initially nonzero, coupling causes the second state to respond as well. At $t=0$, the two contributions combine to recover $\mathbf{q}_0$.
:::

:::{admonition} Example: An exponential without diagonalization
:class: example

Let

```{math}
A=\begin{bmatrix}-1&1\\0&-1\end{bmatrix}
=-I+J,
\qquad
J=\begin{bmatrix}0&1\\0&0\end{bmatrix}.
```

This $A$ has only one independent eigenvector. However, $J^2=0$, so its exponential series stops after the linear term. Because $-I$ and $J$ commute,

```{math}
e^{At}=e^{-t}e^{Jt}
=e^{-t}(I+Jt)
=e^{-t}\begin{bmatrix}1&t\\0&1\end{bmatrix}.
```

The matrix exponential still gives the solution, but a term $te^{-t}$ appears alongside $e^{-t}$. A sum of independent eigenvector contributions alone is insufficient for this matrix.
:::

Every initial-state response approaches zero as $t\to\infty$ exactly when all eigenvalues of $A$ have strictly negative real parts. This remains true without diagonalizability: polynomial factors such as $t$ cannot overcome exponential decay. Eigenvalues on the imaginary axis require more care, since repeated eigenvalues with too few independent eigenvectors can produce growing polynomial factors.

## Knowledge check

:::{admonition} Knowledge check
:class: exercise

1. A mechanical system has three degrees of freedom, two inputs, and one output. After stacking positions and velocities into the state, what are the sizes of the state-space matrices $A$, $B$, $C$, and $D$?
2. Why must matrix factors keep their order? If $P$ and $Q$ are invertible, what is $(PQ)^{-1}$?
3. What does $\det(\lambda I-A)=0$ tell us about the equation $(\lambda I-A)\mathbf{v}=0$? Why must an eigenvector be nonzero?
4. In $\mathbf{q}=V\mathbf{z}$, what do the entries of $\mathbf{z}$ represent? When may we replace $V^{-1}$ with $V^T$?
5. Does a repeated eigenvalue prevent diagonalization? State the condition that actually determines whether diagonalization is possible.
6. Why is $e^{At}$ a matrix exponential rather than an entry-by-entry exponential? What are $e^{A0}$ and $(e^{At})^{-1}$? Must $A$ itself be invertible?
7. Under what condition can we use $e^{(A+B)t}=e^{At}e^{Bt}$? Why does $e^{At}e^{A\tau}=e^{A(t+\tau)}$ always hold for constant $A$?
8. In the two-coupled-state example, what initial state would excite only the mode with eigenvalue $-3$? Write its response.
9. For an undamped mechanical model, distinguish the eigenvalues of $M^{-1}K$ from those of the augmented state matrix. Assume $M$ and $K$ are symmetric and positive definite.
:::

:::{admonition} Solutions
:class: dropdown

1. There are six states. The matrix sizes are $A:6\times6$, $B:6\times2$, $C:1\times6$, and $D:1\times2$. Here $C$ denotes the output matrix, not the mechanical damping matrix.
2. Matrix multiplication generally does not commute, so reversing factors can change the result. The inverse reverses their order: $(PQ)^{-1}=Q^{-1}P^{-1}$.
3. The matrix $\lambda I-A$ is singular, so it has a nonzero null vector satisfying $A\mathbf{v}=\lambda\mathbf{v}$. The zero vector satisfies this equation for every $\lambda$ and therefore cannot identify an eigenvalue or a modal pattern.
4. They are the coefficients of the state in the basis formed by the columns of $V$. For a real orthonormal basis, $V^{-1}=V^T$.
5. Repetition alone does not prevent diagonalization. An $N\times N$ matrix is diagonalizable if it has $N$ independent eigenvectors, including enough independent vectors for each repeated eigenvalue.
6. The defining series uses matrix powers and starts with $I$. Thus, $e^{A0}=I$ and $(e^{At})^{-1}=e^{-At}$. These hold even if $A$ is singular.
7. Commutation, $AB=BA$, guarantees the factorization. The matrices $At$ and $A\tau$ always commute, so the successive-time identity holds.
8. Choose $\mathbf{q}_0=c[1,-1]^T$, with $c\ne0$. Then $\mathbf{q}(t)=ce^{-3t}[1,-1]^T$.
9. The eigenvalues of $M^{-1}K$ are $\omega_i^2>0$, while those of the augmented state matrix are the pairs $\lambda=\pm i\omega_i$. Taking the positive square roots gives the natural angular frequencies.
:::


<!--

### Connect the result to the matrix exponential

The eigendecomposition also provides a way to compute $e^{At}$. Since $V^{-1}V=I$, powers of $A$ simplify to

```{math}
A^2=(VDV^{-1})(VDV^{-1})=VD^2V^{-1},
\qquad
A^k=VD^kV^{-1}.
```

Substituting into the matrix exponential series gives

```{math}
\begin{aligned}
e^{At}
&=I+At+\frac{A^2t^2}{2!}+\frac{A^3t^3}{3!}+\cdots\\
&=V\left(I+Dt+\frac{D^2t^2}{2!}+\frac{D^3t^3}{3!}+\cdots\right)V^{-1}\\
&=Ve^{Dt}V^{-1}.
\end{aligned}
```

Thus, the matrix exponential carries out the same three operations: express the initial state in the eigenvector basis, evolve each coordinate independently, and transform back. This explains the structure hidden in the compact expression $\mathbf{q}(t)=e^{At}\mathbf{q}_0$. -->
