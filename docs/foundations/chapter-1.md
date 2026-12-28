# The Space of Rough Paths

This chapter develops the analytical foundations of rough path theory. We define $p$-variation, study its basic properties, introduce iterated integrals and Chen's relation, and give the precise definition of a rough path. All proofs are complete; exercises are provided at the end of each section.

---

## 1.1 The $p$-variation

The central analytical tool of rough path theory is the $p$-variation, which quantifies the regularity of a path without requiring differentiability.

!!! definition "Definition 1.1.1 ($p$-variation)"
    Let $T > 0$, $d \in \mathbb{N}$, and $p \in [1, \infty)$. Let $X : [0,T] \to \mathbb{R}^d$ be a function. A **partition** of $[0,T]$ is a finite set $\mathcal{P} = \{0 = t_0 < t_1 < \cdots < t_n = T\}$. We write $[s,t] \in \mathcal{P}$ to mean that $[s,t] = [t_{i-1}, t_i]$ for some $i$. The **$p$-variation** of $X$ over $[0,T]$ is

    $$
    V_p(X; [0,T]) := \sup_{\mathcal{P}} \left( \sum_{[s,t] \in \mathcal{P}} |X_t - X_s|^p \right)^{1/p} \in [0, \infty],
    $$

    where $|\cdot|$ denotes the Euclidean norm on $\mathbb{R}^d$ and the supremum is over all partitions of $[0,T]$. We say $X$ has **finite $p$-variation** if $V_p(X; [0,T]) < \infty$.

!!! definition "Definition 1.1.2 (Space $\mathcal{C}^{p\text{-var}}$)"
    Let $\mathcal{C}^{p\text{-var}}([0,T], \mathbb{R}^d)$ denote the set of continuous functions $X : [0,T] \to \mathbb{R}^d$ with $V_p(X; [0,T]) < \infty$. For $X \in \mathcal{C}^{p\text{-var}}$, define

    $$
    \|X\|_{p\text{-var}} := |X_0| + V_p(X; [0,T]).
    $$

!!! proposition "Proposition 1.1.3"
    $(\mathcal{C}^{p\text{-var}}([0,T], \mathbb{R}^d), \|\cdot\|_{p\text{-var}})$ is a normed vector space.

!!! proof
    **Vector space.** Let $X, Y \in \mathcal{C}^{p\text{-var}}$ and $\lambda \in \mathbb{R}$. For any partition $\mathcal{P}$,

    $$
    \begin{aligned}
    \sum_{[s,t] \in \mathcal{P}} |(X+Y)_t - (X+Y)_s|^p
    &\leq \sum_{[s,t] \in \mathcal{P}} \big(|X_t - X_s| + |Y_t - Y_s|\big)^p \\
    &\leq 2^{p-1} \sum_{[s,t] \in \mathcal{P}} \big(|X_t - X_s|^p + |Y_t - Y_s|^p\big) \\
    &\leq 2^{p-1} \big(V_p(X)^p + V_p(Y)^p\big) < \infty,
    \end{aligned}
    $$

    where we used $(a+b)^p \leq 2^{p-1}(a^p + b^p)$ for $a,b \geq 0$, $p \geq 1$ (convexity of $x \mapsto x^p$). Taking the supremum over $\mathcal{P}$ and then the $1/p$-power gives $V_p(X+Y) \leq 2^{(p-1)/p}(V_p(X)^p + V_p(Y)^p)^{1/p} < \infty$. Similarly, $V_p(\lambda X) = |\lambda| V_p(X) < \infty$. Continuity of $X+Y$ and $\lambda X$ is immediate.

    **Norm axioms.**
    - $\|X\|_{p\text{-var}} \geq 0$ and $\|X\|_{p\text{-var}} = 0 \iff X_0 = 0$ and $V_p(X) = 0 \iff X \equiv 0$ (since $V_p(X) = 0$ implies all increments vanish).
    - $\|\lambda X\|_{p\text{-var}} = |\lambda X_0| + V_p(\lambda X) = |\lambda| \big(|X_0| + V_p(X)\big) = |\lambda| \|X\|_{p\text{-var}}$.
    - Triangle inequality: for any partition $\mathcal{P}$, by Minkowski's inequality in $\ell^p$,

      $$
      \left(\sum_{[s,t]} |(X+Y)_t - (X+Y)_s|^p\right)^{1/p}
      \leq \left(\sum_{[s,t]} |X_t - X_s|^p\right)^{1/p} + \left(\sum_{[s,t]} |Y_t - Y_s|^p\right)^{1/p}.
      $$

      Taking the supremum over $\mathcal{P}$ yields $V_p(X+Y) \leq V_p(X) + V_p(Y)$. Adding $|(X+Y)_0| \leq |X_0| + |Y_0|$ gives $\|X+Y\|_{p\text{-var}} \leq \|X\|_{p\text{-var}} + \|Y\|_{p\text{-var}}$. $\square$

!!! proposition "Proposition 1.1.4 (Embedding of variation spaces)"
    Let $1 \leq p < q < \infty$. Then $\mathcal{C}^{p\text{-var}}([0,T], \mathbb{R}^d) \subset \mathcal{C}^{q\text{-var}}([0,T], \mathbb{R}^d)$ and

    $$
    V_q(X; [0,T]) \leq V_p(X; [0,T]).
    $$

!!! proof
    Let $X \in \mathcal{C}^{p\text{-var}}$. For any partition $\mathcal{P}$ and any interval $[s,t] \in \mathcal{P}$,

    $$
    |X_t - X_s| \leq V_p(X; [s,t]) \leq V_p(X; [0,T]).
    $$

    Therefore,

    $$
    \begin{aligned}
    \sum_{[s,t] \in \mathcal{P}} |X_t - X_s|^q
    &= \sum_{[s,t] \in \mathcal{P}} |X_t - X_s|^{q-p} \cdot |X_t - X_s|^p \\
    &\leq \big(V_p(X; [0,T])\big)^{q-p} \sum_{[s,t] \in \mathcal{P}} |X_t - X_s|^p \\
    &\leq \big(V_p(X; [0,T])\big)^{q-p} \cdot \big(V_p(X; [0,T])\big)^p \\
    &= \big(V_p(X; [0,T])\big)^q.
    \end{aligned}
    $$

    Taking the $1/q$-power and then the supremum over $\mathcal{P}$ gives $V_q(X) \leq V_p(X) < \infty$. $\square$

!!! proposition "Proposition 1.1.5 (Hölder paths have finite $p$-variation)"
    Let $\alpha \in (0,1]$ and $p = 1/\alpha$. If $X : [0,T] \to \mathbb{R}^d$ is $\alpha$-Hölder continuous, i.e.,

    $$
    |X_t - X_s| \leq C |t-s|^\alpha \quad \text{for all } s,t \in [0,T],
    $$

    then $V_p(X; [0,T]) \leq C T^\alpha < \infty$.

!!! proof
    For any partition $\mathcal{P} = \{0 = t_0 < \cdots < t_n = T\}$,

    $$
    \begin{aligned}
    \sum_{i=1}^n |X_{t_i} - X_{t_{i-1}}|^p
    &\leq \sum_{i=1}^n C^p |t_i - t_{i-1}|^{\alpha p} \\
    &= C^p \sum_{i=1}^n |t_i - t_{i-1}| \quad (\text{since } \alpha p = 1) \\
    &= C^p T.
    \end{aligned}
    $$

    Taking the $1/p$-power: $V_p(X) \leq C T^{1/p} = C T^\alpha$. $\square$

!!! example "Example 1.1.6 (Brownian motion)"
    Let $B = (B_t)_{t \geq 0}$ be a one-dimensional Brownian motion. By Lévy's modulus of continuity theorem, almost surely,

    $$
    \limsup_{h \downarrow 0} \sup_{t \in [0,T-h]} \frac{|B_{t+h} - B_t|}{\sqrt{2h \log(1/h)}} = 1.
    $$

    In particular, for any $\alpha < 1/2$, $B$ is almost surely $\alpha$-Hölder continuous on $[0,T]$. By Proposition 1.1.5, $V_p(B; [0,T]) < \infty$ almost surely for all $p > 2$. On the other hand, $V_2(B; [0,T]) = \infty$ almost surely (this follows from the fact that the quadratic variation $\sum |B_{t_i} - B_{t_{i-1}}|^2 \to T$ in probability as the mesh tends to $0$, but the $2$-variation takes the supremum over all partitions, which is infinite).

!!! exercise "Exercise 1.1.7"
    Let $X : [0,T] \to \mathbb{R}$ be continuously differentiable. Show that $V_1(X; [0,T]) = \int_0^T |X'_t| \, dt$.

!!! exercise "Exercise 1.1.8"
    Show that $V_p(X; [0,T])$ is superadditive in the interval: for $0 \leq s < u < t \leq T$,

    $$
    V_p(X; [s,t])^p \geq V_p(X; [s,u])^p + V_p(X; [u,t])^p.
    $$

!!! exercise "Exercise 1.1.9"
    Give an example of a continuous function $X : [0,1] \to \mathbb{R}$ with $V_p(X) < \infty$ for all $p > 1$ but $V_1(X) = \infty$.

---

## 1.2 The tensor algebra and iterated integrals

We now introduce the algebraic structure that encodes iterated integrals.

!!! definition "Definition 1.2.1 (Truncated tensor algebra)"
    Let $d, N \in \mathbb{N}$. The **truncated tensor algebra** of level $N$ over $\mathbb{R}^d$ is

    $$
    T^N(\mathbb{R}^d) := \bigoplus_{n=0}^N (\mathbb{R}^d)^{\otimes n},
    $$

    where $(\mathbb{R}^d)^{\otimes 0} := \mathbb{R}$ and $(\mathbb{R}^d)^{\otimes n} := \mathbb{R}^d \otimes \cdots \otimes \mathbb{R}^d$ ($n$ times). Elements are written $\mathbf{a} = (a^{(0)}, a^{(1)}, \ldots, a^{(N)})$ with $a^{(n)} \in (\mathbb{R}^d)^{\otimes n}$.

    The **tensor product** $\otimes : T^N(\mathbb{R}^d) \times T^N(\mathbb{R}^d) \to T^N(\mathbb{R}^d)$ is defined by

    $$
    (\mathbf{a} \otimes \mathbf{b})^{(n)} := \sum_{k=0}^n a^{(k)} \otimes b^{(n-k)},
    $$

    where terms with index $> N$ are discarded.

!!! definition "Definition 1.2.2 (Iterated integrals of a smooth path)"
    Let $X : [0,T] \to \mathbb{R}^d$ be continuously differentiable. For $n \geq 1$ and $0 \leq s < t \leq T$, the **$n$-th iterated integral** of $X$ over $[s,t]$ is

    $$
    X^{n}_{s,t} := \int_{s < u_1 < \cdots < u_n < t} dX_{u_1} \otimes \cdots \otimes dX_{u_n} \in (\mathbb{R}^d)^{\otimes n}.
    $$

    In coordinates, for indices $i_1, \ldots, i_n \in \{1, \ldots, d\}$,

    $$
    (X^{n}_{s,t})^{i_1 \cdots i_n} = \int_{s < u_1 < \cdots < u_n < t} dX^{i_1}_{u_1} \cdots dX^{i_n}_{u_n}.
    $$

    We set $X^0_{s,t} := 1 \in \mathbb{R}$ and $X^1_{s,t} := X_t - X_s$. The **step-$N$ lift** of $X$ is

    $$
    S_N(X)_{s,t} := \big(1, X^1_{s,t}, X^2_{s,t}, \ldots, X^N_{s,t}\big) \in T^N(\mathbb{R}^d).
    $$

!!! theorem "Theorem 1.2.3 (Chen's relation)"
    Let $X : [0,T] \to \mathbb{R}^d$ be continuously differentiable. Then for all $0 \leq s < u < t \leq T$ and all $N \geq 1$,

    $$
    S_N(X)_{s,t} = S_N(X)_{s,u} \otimes S_N(X)_{u,t}.
    $$

    Equivalently, for each $n \in \{1, \ldots, N\}$,

    $$
    X^n_{s,t} = \sum_{k=0}^n X^k_{s,u} \otimes X^{n-k}_{u,t}.
    $$

!!! proof
    We prove the coordinate-free version by induction on $n$. The case $n=1$ is trivial: $X^1_{s,t} = X_t - X_s = (X_u - X_s) + (X_t - X_u) = X^1_{s,u} + X^1_{u,t}$.

    Assume the result holds for all levels $< n$. By definition,

    $$
    X^n_{s,t} = \int_{s < u_1 < \cdots < u_n < t} dX_{u_1} \otimes \cdots \otimes dX_{u_n}.
    $$

    Decompose the domain $\{s < u_1 < \cdots < u_n < t\}$ according to the position of $u$:
    - All $u_i < u$: contribution is $X^n_{s,u}$.
    - All $u_i > u$: contribution is $X^n_{u,t}$.
    - Some $u_i < u$ and some $u_j > u$: there exists $k \in \{1, \ldots, n-1\}$ such that $u_1, \ldots, u_k < u < u_{k+1}, \ldots, u_n$. The contribution is

      $$
      \int_{s < u_1 < \cdots < u_k < u} dX_{u_1} \otimes \cdots \otimes dX_{u_k} \otimes \int_{u < u_{k+1} < \cdots < u_n < t} dX_{u_{k+1}} \otimes \cdots \otimes dX_{u_n}
      = X^k_{s,u} \otimes X^{n-k}_{u,t}.
      $$

    Summing over all possible $k$ gives

    $$
    X^n_{s,t} = \sum_{k=0}^n X^k_{s,u} \otimes X^{n-k}_{u,t},
    $$

    where $X^0_{s,u} = 1$ and $X^0_{u,t} = 1$ account for the cases $k=0$ (all $u_i > u$) and $k=n$ (all $u_i < u$). $\square$

!!! proposition "Proposition 1.2.4 (Shuffle relation / integration by parts)"
    Let $X : [0,T] \to \mathbb{R}^d$ be continuously differentiable. Then for all $s < t$,

    $$
    X^1_{s,t} \otimes X^1_{s,t} = X^2_{s,t} + \widetilde{X^2_{s,t}},
    $$

    where $\widetilde{\cdot}$ denotes the tensor transpose: for $A = \sum_{i,j} A^{ij} e_i \otimes e_j$, we set $\widetilde{A} := \sum_{i,j} A^{ij} e_j \otimes e_i$.

!!! proof
    In coordinates,

    $$
    \begin{aligned}
    (X^1_{s,t} \otimes X^1_{s,t})^{ij}
    &= (X^i_t - X^i_s)(X^j_t - X^j_s) \\
    &= \int_s^t (X^i_u - X^i_s) \, dX^j_u + \int_s^t (X^j_u - X^j_s) \, dX^i_u \\
    &= (X^2_{s,t})^{ij} + (X^2_{s,t})^{ji},
    \end{aligned}
    $$

    where the second equality is integration by parts for the product of two $C^1$ functions. $\square$

!!! exercise "Exercise 1.2.5"
    Prove that for a smooth path $X$,

    $$
    X^3_{s,t} = \frac{1}{6} X^1_{s,t} \otimes X^1_{s,t} \otimes X^1_{s,t}
    $$

    if and only if $d = 1$ (i.e., $X$ is scalar-valued).

!!! exercise "Exercise 1.2.6"
    Let $X_t = (t, t^2)$ in $\mathbb{R}^2$. Compute $X^2_{0,1}$ explicitly as a $2 \times 2$ matrix.

---

## 1.3 Rough paths: the definition

We now give the precise definition of a rough path. The key idea is to axiomatize the properties that iterated integrals of smooth paths satisfy (Chen's relation and analytic bounds) and take these as the definition for general paths.

!!! definition "Definition 1.3.1 (Multiplicative functional)"
    Let $N \in \mathbb{N}$ and $T > 0$. Let $\Delta_T := \{(s,t) : 0 \leq s \leq t \leq T\}$. A **multiplicative functional** of level $N$ with values in $T^N(\mathbb{R}^d)$ is a continuous map

    $$
    \mathbf{X} : \Delta_T \to T^N(\mathbb{R}^d), \quad (s,t) \mapsto \mathbf{X}_{s,t} = (\mathbf{X}^0_{s,t}, \mathbf{X}^1_{s,t}, \ldots, \mathbf{X}^N_{s,t}),
    $$

    such that $\mathbf{X}^0_{s,t} = 1$ for all $(s,t) \in \Delta_T$, $\mathbf{X}_{t,t} = (1, 0, \ldots, 0)$ for all $t$, and **Chen's relation** holds:

    $$
    \mathbf{X}_{s,t} = \mathbf{X}_{s,u} \otimes \mathbf{X}_{u,t} \quad \text{for all } 0 \leq s < u < t \leq T.
    $$

!!! definition "Definition 1.3.2 ($p$-rough path)"
    Let $p \in [1, \infty)$ and set $N := \lfloor p \rfloor$. A **$p$-rough path** over $\mathbb{R}^d$ is a multiplicative functional $\mathbf{X}$ of level $N$ such that for each $n \in \{1, \ldots, N\}$,

    $$
    \|\mathbf{X}^n\|_{p/n\text{-var}} := \sup_{\mathcal{P}} \left( \sum_{[s,t] \in \mathcal{P}} |\mathbf{X}^n_{s,t}|^{p/n} \right)^{n/p} < \infty,
    $$

    where $|\cdot|$ denotes any fixed norm on $(\mathbb{R}^d)^{\otimes n}$ (all norms are equivalent). The space of $p$-rough paths is denoted $\mathscr{C}^p([0,T], \mathbb{R}^d)$.

!!! remark "Remark 1.3.3"
    - For $p \in [1,2)$, we have $N = 1$, so a $p$-rough path is just a path $X$ of finite $p$-variation. This recovers the classical theory.
    - For $p \in [2,3)$, we have $N = 2$, so a $p$-rough path is a pair $\mathbf{X} = (X, \mathbb{X})$ where $X = \mathbf{X}^1$ has finite $p$-variation and $\mathbb{X} = \mathbf{X}^2$ has finite $p/2$-variation, satisfying Chen's relation $\mathbb{X}_{s,t} = \mathbb{X}_{s,u} + \mathbb{X}_{u,t} + X_{s,u} \otimes X_{u,t}$.
    - Brownian motion requires $p \in (2,3)$, hence $N = 2$.

!!! definition "Definition 1.3.4 (Geometric $p$-rough path)"
    A $p$-rough path $\mathbf{X}$ is **geometric** (or **weakly geometric**) if it lies in the closure of $\{S_N(X) : X \text{ smooth}\}$ in the $p$-variation topology (defined below). Equivalently, $\mathbf{X}$ takes values in the **free nilpotent group** $G^N(\mathbb{R}^d) \subset T^N(\mathbb{R}^d)$, defined as the set of $\mathbf{g} \in T^N(\mathbb{R}^d)$ with $\mathbf{g}^{(0)} = 1$ that satisfy the **shuffle relations**: for all $n, m \geq 1$ with $n + m \leq N$,

    $$
    \mathbf{g}^n \otimes \mathbf{g}^m = \sum_{\sigma \in \text{Shuf}(n,m)} \sigma(\mathbf{g}^{n+m}),
    $$

    where $\text{Shuf}(n,m)$ is the set of $(n,m)$-shuffles.

!!! definition "Definition 1.3.5 (Rough path metric)"
    For $\mathbf{X}, \mathbf{Y} \in \mathscr{C}^p$, define the **inhomogeneous $p$-variation distance**

    $$
    \varrho_{p\text{-var}}(\mathbf{X}, \mathbf{Y}) := \sum_{n=1}^N \|\mathbf{X}^n - \mathbf{Y}^n\|_{p/n\text{-var}},
    $$

    and the **homogeneous $p$-variation distance**

    $$
    \hat\varrho_{p\text{-var}}(\mathbf{X}, \mathbf{Y}) := \max_{1 \leq n \leq N} \|\mathbf{X}^n - \mathbf{Y}^n\|_{p/n\text{-var}}^{1/n}.
    $$

!!! proposition "Proposition 1.3.6"
    $(\mathscr{C}^p, \varrho_{p\text{-var}})$ is a complete metric space.

!!! proof
    **Metric axioms.** Symmetry and the triangle inequality follow from the corresponding properties of each $\|\cdot\|_{p/n\text{-var}}$ (Proposition 1.1.3 applied level by level). If $\varrho_{p\text{-var}}(\mathbf{X}, \mathbf{Y}) = 0$, then $\mathbf{X}^n_{s,t} = \mathbf{Y}^n_{s,t}$ for all $n$ and all $(s,t)$, so $\mathbf{X} = \mathbf{Y}$.

    **Completeness.** Let $(\mathbf{X}_k)_{k \in \mathbb{N}}$ be a Cauchy sequence in $\mathscr{C}^p$. For each $n$, $(\mathbf{X}_k^n)_{k}$ is Cauchy in the Banach space of $(p/n)$-variation functions on $\Delta_T$ (completeness of variation spaces is proved similarly to Proposition 1.1.3). Let $\mathbf{X}^n$ be the limit. By construction, $\mathbf{X}^0_{s,t} = 1$ and $\mathbf{X}_{t,t} = (1,0,\ldots,0)$. Chen's relation is preserved under limits: for fixed $s < u < t$,

    $$
    \mathbf{X}_{k,s,t} = \mathbf{X}_{k,s,u} \otimes \mathbf{X}_{k,u,t} \xrightarrow{k \to \infty} \mathbf{X}_{s,t} = \mathbf{X}_{s,u} \otimes \mathbf{X}_{u,t},
    $$

    since tensor product is continuous and convergence in $p/n$-variation implies pointwise convergence. The analytic bounds $\|\mathbf{X}^n\|_{p/n\text{-var}} < \infty$ follow from the Cauchy property. Hence $\mathbf{X} \in \mathscr{C}^p$ and $\mathbf{X}_k \to \mathbf{X}$ in $\varrho_{p\text{-var}}$. $\square$

!!! exercise "Exercise 1.3.7"
    Show that the homogeneous distance $\hat\varrho_{p\text{-var}}$ satisfies the scaling property: for $\lambda > 0$ and the dilated rough path $\delta_\lambda \mathbf{X} := (\lambda \mathbf{X}^1, \lambda^2 \mathbf{X}^2, \ldots, \lambda^N \mathbf{X}^N)$,

    $$
    \hat\varrho_{p\text{-var}}(\delta_\lambda \mathbf{X}, \delta_\lambda \mathbf{Y}) = \lambda \, \hat\varrho_{p\text{-var}}(\mathbf{X}, \mathbf{Y}).
    $$

!!! exercise "Exercise 1.3.8"
    Let $\mathbf{X} = (X, \mathbb{X})$ be a $p$-rough path with $p \in [2,3)$. Show that the **anti-symmetric part** $\mathbb{A}_{s,t} := \frac{1}{2}(\mathbb{X}_{s,t} - \widetilde{\mathbb{X}_{s,t}})$ (the **Lévy area**) satisfies Chen's relation in the form

    $$
    \mathbb{A}_{s,t} = \mathbb{A}_{s,u} + \mathbb{A}_{u,t} + \frac{1}{2} X_{s,u} \wedge X_{u,t},
    $$

    where $a \wedge b := a \otimes b - b \otimes a$.

---

## 1.4 Summary

We have established:

1. **§1.1**: The $p$-variation $V_p(X)$ and the normed space $\mathcal{C}^{p\text{-var}}$. Key results: Proposition 1.1.4 (embedding $p < q$), Proposition 1.1.5 (Hölder $\Rightarrow$ finite $p$-variation).

2. **§1.2**: The truncated tensor algebra $T^N(\mathbb{R}^d)$, iterated integrals $X^n_{s,t}$ for smooth paths, **Chen's relation** (Theorem 1.2.3): $S_N(X)_{s,t} = S_N(X)_{s,u} \otimes S_N(X)_{u,t}$, and the **shuffle relation** (Proposition 1.2.4).

3. **§1.3**: The definition of a **$p$-rough path** as a multiplicative functional with finite $(p/n)$-variation at each level $n$. The metric space $(\mathscr{C}^p, \varrho_{p\text{-var}})$ is complete (Proposition 1.3.6). **Geometric rough paths** are those satisfying the shuffle relations.

The next chapter constructs the canonical lift of Brownian motion to a geometric $p$-rough path for $p \in (2,3)$, using the Kolmogorov criterion and the estimator

$$
\mathbb{E}\big[|B_{s,t}|^p\big] \lesssim |t-s|^{p/2}, \quad \mathbb{E}\big[|\mathbb{B}_{s,t}|^p\big] \lesssim |t-s|^{p}.
$$