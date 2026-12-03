# Finite-field mathematics: research revision and new exact identities

*Hessian dynamics, twist-paired moments, and rational two-torsion*

**Research supplement 08** · 27 November 2026

**Curator** Louis Desbiens\
**Mathematical development** OpenAI’s ChatGPT\
**Status** Proposed results awaiting independent specialist review\
**Source edition** [`286d1c5`](https://github.com/desbiensl/AI_Developed_Finite_Field_Mathematics/tree/286d1c598fc63652b94f44b3cdfa9d4ab99bf1b8) · CC BY 4.0

## Abstract

An explicit change of variable identifies the norm-three complex-multiplication quotient with the Hessian map. For an elliptic curve of odd rational order, the sum of the fourth Fourier moments of the curve and its quadratic twist is $`4q^2+2q`$. For arbitrary rational two-torsion, an autocorrelation is expressed as a sum of elliptic traces. The complete auxiliary family also gives a Fourier energy bound and a geometric obstruction to an isogeny between two related families.

**Keywords** Hessian map, Lattès dynamics, elliptic curves, quadratic twists, Fourier moments.

## Overview and relation to the earlier manuscripts

Article VII's autocorrelation identity gives access to twist-paired moments and to Fourier coefficients of the auxiliary family. The norm-three map of Articles II and III also admits a direct comparison with Hessian dynamics.

Four consequences are developed below.

1. An exact conjugacy between the repository's norm-three CM quotient map and the Hessian map in Mula, Pintore and Taufer's July 2026 revision [1]. The ternary Kummer observable also acquires a universal Hessian expression.
2. An exact fourth Fourier moment for a curve paired with its quadratic twist. The equal mixture of their spectra, normalized by $`\sqrt q`$, has second moment $`1`$ and fourth absolute moment $`2+1/q`$.
3. A corrected autocorrelation formula for every finite rational elliptic group. Rational two-torsion introduces additional elliptic traces, exact large correlations at two-torsion shifts, and forced Fourier zeros.
4. An additive Fourier-complexity theorem for the full auxiliary elliptic family, connecting the project to a July 2026 preprint on Fourier ratios [2].

The paired fourth moment and the all-group identity have been checked in exact arithmetic over all nonsingular short Weierstrass models at every prime from $`5`$ through $`43`$. The new checker includes composite and noncyclic groups. The source papers below predate the repository's November edition; this is a newly developed comparison with recent research, not a claim that these papers appeared after the repository.

### Status of the seven original manuscripts

| Manuscript | Assessment from this review | Recommended revision |
|:--|:--|:--|
| I: osculation and divisor reduction | The reviewed elementary divisor and local-algebra arguments are internally consistent. | Preserve the distinction between coordinate sums and elliptic group sums. |
| II: primitive CM dynamics | The specific order certificate remains useful; the quotient dynamics has an exact Hessian interpretation. | Add the conjugacy and identify the specific arithmetic example separately from the established dynamical framework. |
| III: EDS and Kummer sequences | The reviewed branch-layer and normalization calculations are consistent. Geometric independence and conductor applications still need specialist review. | Express the cubic atom as a Hessian preimage polynomial; compare additive-index and multiplicative-orbit results carefully. |
| IV: quaternionic Fourier and semicircle laws | The finite-cover Fourier argument and the full asymptotic claims have different dependencies. No counterexample was found in the reviewed scope. | Retain the proposed status of the full group, higher moments, and semicircle theorem. |
| V: scalar-observable symmetry | The elementary symmetry, normalization, and surrogate-model arguments are consistent on review. | Keep the random surrogate distinct from the deterministic arithmetic sequence. |
| VI: technical evidence | Useful explicit geometry and Frobenius bookkeeping. | Add proof-obligation references; finite matrices do not certify sheaf descent. |
| VII: exact autocorrelation | The short proof checks algebraically, including the midpoint and infinity corrections. | Use it as the foundation for the finite extensions proved below. |

These assessments are scoped mathematical reviews. They are not an exhaustive novelty audit or a complete specialist verification of every claim.

## Exact connection to recent Hessian dynamics

### The quotient map is conjugate to the Hessian map

For $`E_b:y^2=x^3+b`$, $`b\ne0`$, the norm-three CM quotient in the coordinate $`t=x(P)^3`$ is

```math
F_b(t)=-\frac{(t+4b)^3}{27t^2}.
```

Mula, Pintore and Taufer study the Hessian transformation

```math
\mathcal H(j)=-\frac{(j-6912)^3}{27j^2}
```

as a rigid Lattès map [1, equations (5)--(6), Theorem 3.19 and Corollary 3.20]. Their latest reviewed version is dated 31 July 2026 and is accepted/in press in *Mathematics of Computation*.

<a id="result-1"></a>

**Proposed Proposition 1.** In characteristic different from $`2`$ and $`3`$, the linear map

```math
L_b(t)=-\frac{1728}{b}t
```

satisfies the exact projective identity

```math
\boxed{L_b\circ F_b=\mathcal H\circ L_b.}
```

**Proof.** Put $`c=-1728/b`$. Since $`6912/c=-4b`$,

```math
\mathcal H(ct)
=-\frac{(ct-6912)^3}{27c^2t^2}
=-c\frac{(t+4b)^3}{27t^2}
=cF_b(t).
```

Equality as rational functions gives equality on the projective line, including poles and infinity. The identity is also checked symbolically in the accompanying program.

Geometrically, if $`\phi^2+\phi+1=0`$, then

```math
2+\phi=-\phi(1+2\phi).
```

Thus the two norm-three endomorphisms differ by a sixfold unit, which disappears under the quotient. The symbol $`j`$ here is the parameter of the auxiliary Hessian system. The original curve $`E_b`$ still has $`j(E_b)=0`$.

### The ternary atom becomes a universal Hessian observable

Define

```math
f_b(t)=(t+4b)^3-108bt^2,\qquad
P_H(j)=(j-6912)^3+186624j^2.
```

Then the same $`c=-1728/b`$ gives

```math
\boxed{c^3f_b(j/c)=P_H(j),\qquad
\mathcal H(j)-6912=-\frac{P_H(j)}{27j^2}.}
```

For $`b=7`$, $`f_b(t)=t^3-672t^2+2352t+21952`$, the cubic atom of Article III. Over a finite field with $`q\equiv1\pmod3`$, let $`\chi_3`$ be a nontrivial cubic character. It ignores the factor $`c^3`$, so the repository's sequence can be written

```math
A_r=\chi_3(P_H(j_r)),\qquad j_{r+1}=\mathcal H(j_r).
```

The zeros of $`P_H`$ are the Hessian preimages of $`6912`$, whose subsequent orbit is $`6912\mapsto0\mapsto\infty`$. This identifies the Kummer branch construction with a concrete inverse-image structure of the Hessian system. It does not, by itself, prove the manuscript's independence, 78-position recurrence, or 39-word statements.

### What the secp256k1 certificate now means

If $`n`$ is the secp256k1 group order, Article II's certified primitive scalar produces a single quotient cycle of length

```math
M=\frac{n-1}{6}
\approx1.92986815395527\times10^{76}.
```

Under $`j_P=-(1728/7)x(P)^3`$, it is a Hessian cycle of approximately $`2^{253.415}`$ states. Article II's predecessor calculation shows that it is isolated in the full rational Hessian graph: each state has exactly one rational predecessor. This agrees with [1, Theorem 7.5], since

```math
j_P-1728=-\frac{1728}{7}y(P)^2
```

is a nonsquare for these secp256k1 parameters. Here $`\chi_p(-3)=1`$ and $`\chi_p(7)=-1`$; otherwise a point $`(0,\sqrt7)`$ would contradict the prime-order group's lack of three-torsion.

The cycle length is deduced from the order certificate; the enormous cycle has not been enumerated. Its historical novelty has not been established. The conjugacy does not solve the inverse orbit-index problem.

For a small example, over $`\mathbf F_{43}`$ the curve $`y^2=x^3+7`$ has $`31`$ points. Its quotient maps to the isolated Hessian cycle

```math
10\longmapsto40\longmapsto37\longmapsto20
\longmapsto38\longmapsto10.
```

## Exact moments for the full auxiliary family

Let $`k=\mathbf F_q`$ have characteristic greater than three, and let

```math
E:y^2=g(x)=x^3+ax+b,\qquad
\Delta_0=-4a^3-27b^2\ne0.
```

Assume $`N=\lvert E(k)\rvert`$ is odd, equivalently that $`g`$ has no root in $`k`$. Extend the quadratic character by $`\chi(0)=0`$, and write

```math
t=a_E=q+1-N,\qquad h(x)=\chi(g(x)).
```

Thus $`h(x)^2=1`$ for every $`x\in k`$. For every field parameter $`u`$, not only those occurring as rational point coordinates, let

```math
H_u:w^2=(x-u)g(x),\qquad A(u)=q+1-\#H_u(k).
```

Each quartic is squarefree and has a rational branch point and two rational points at infinity. Its smooth completion is an elliptic curve. Point counting gives

```math
A(u)=-1-\sum_{x\in k}h(x)\chi(x-u).
```

The constant $`-1`$ is required by the two points at infinity.

<a id="result-2"></a>

**Proposed Proposition 2.** The complete parameter family has the exact moments

```math
\boxed{\sum_{u\in k}A(u)=-q,\qquad
\sum_{u\in k}A(u)^2=q^2+q-t^2.}
```

**Proof.** Set $`B(u)=\sum_xh(x)\chi(x-u)`$. The elementary quadratic-character identities are

```math
\sum_u\chi(x-u)=0,\qquad
\sum_u\chi(x-u)\chi(y-u)=
\begin{cases}q-1,&x=y,\\-1,&x\ne y.\end{cases}
```

Therefore

```math
\sum_uB(u)=0,\qquad
\sum_uB(u)^2
=q\sum_xh(x)^2-\left(\sum_xh(x)\right)^2=q^2-t^2.
```

Substitute $`A=-1-B`$. In particular the full family's mean is $`-1`$, and its variance is $`q-t^2/q`$.

The distinction between parameter measures matters: summing over $`u\in k`$ differs from summing over nonzero $`T\in E(k)`$. The latter assigns multiplicity $`1+h(u)`$ to a parameter.

## An exact fourth Fourier moment for a quadratic-twist pair

Choose a nonsquare $`d\in k^\times`$ and write the quadratic twist as

```math
E^{(d)}:y^2=g_d(x)=x^3+d^2ax+d^3b.
```

Because $`g_d(du)=d^3g(u)`$, the point multiplicities above $`u`$ on $`E`$ and above $`du`$ on $`E^{(d)}`$ are $`1+h(u)`$ and $`1-h(u)`$. The twist has odd order $`N_d=q+1+t`$.

The auxiliary curves are actually isomorphic over $`k`$:

```math
H_u\simeq H^{(d)}_{du},\qquad x'=dx,\quad w'=d^2w.
```

The right side of the quartic equation scales by $`d^4`$, so their traces agree. Consequently,

```math
\sum_{T\in E(k),\ T\ne O}a(H_T)^2+
\sum_{T\in E^{(d)}(k),\ T\ne O}a(H_T)^2
=2(q^2+q-t^2).
```

For either curve $`F`$, define

```math
f_F(O)=0,\qquad f_F(P)=\chi(y(P)),\qquad
S_F(\psi)=\sum_{P\in F(k)}f_F(P)\psi(P),
```

where $`\psi`$ runs over the entire character group of $`F(k)`$. No cyclicity or primality assumption is needed.

Article VII's elementary identity, with $`\varepsilon=\chi(-1)`$, reads

```math
C_F(T):=\sum_Pf_F(P)f_F(P+T)
=\begin{cases}
\#F(k)-1,&T=O,\\[0pt]
-\varepsilon a(H_T),&T\ne O.
\end{cases}
```

For completeness, its proof uses $`Q=T-P`$, $`R=2P-T`$, and

```math
x(P-Q)-x(P+Q)=\frac{4y(P)y(Q)}{(x(P)-x(Q))^2}.
```

Doubling is bijective on an odd-order group. The midpoint $`P=Q`$ contributes $`1`$; the two zero-product inputs contribute zero. Thus $`(f*f)(T)=1+\sum_x\chi((x-u)g(x))=-a(H_u)`$, giving the stated correlation formula.

<a id="result-3"></a>

**Proposed Theorem 3.** Let

```math
M_4(F)=\frac1{\#F(k)}\sum_{\psi\in\widehat{F(k)}}|S_F(\psi)|^4.
```

Then

```math
\boxed{M_4(E)+M_4(E^{(d)})=4q^2+2q.}
```

**Proof.** The Fourier transform of $`C_F`$ is $`|S_F|^2`$, so finite Parseval gives

```math
M_4(F)=\sum_{T\in F(k)}C_F(T)^2
=(\#F(k)-1)^2+\sum_{T\ne O}a(H_T)^2.
```

Adding the two curves yields

```math
(q-t)^2+(q+t)^2+2(q^2+q-t^2)=4q^2+2q.
```

This derivation uses the elementary correlation identity and character orthogonality. It does not use the proposed convolution group, higher Catalan moments, or a limiting law.

### Correct normalization and interpretation

Give each curve's empirical spectrum total mass $`1/2`$, and normalize its coefficients by $`\sqrt q`$. For $`\varepsilon=-1`$, multiply the spectrum by $`-i`$ to make it real; for $`\varepsilon=1`$, it is already real. Calling this real spectral variable $`Y`$, the equal mixture has

```math
\boxed{\mathbb{E}_{\mathrm{mix}}Y^2=1,\qquad
\mathbb{E}_{\mathrm{mix}}Y^4=2+\frac1q.}
```

The semicircle distribution on $`[-2,2]`$ has second and fourth moments $`1`$ and $`2`$. The new identity supplies an exact finite correction at the fourth moment. It does not prove the individual fourth moments approach $`2`$, determine all higher moments, or establish independence of coefficients.

Uniformly pooling the $`N+N_d`$ coefficients would assign unequal weights to the curves. For example, its second moment would be $`1+t^2/[q(q+1)]`$, not exactly $`1`$.

| Field and curve | $`N`$ | $`M_4(E)`$ | Twist order | $`M_4(E^{(d)})`$ | Sum |
|:--|--:|--:|--:|--:|--:|
| $`\mathbf F_7,\ y^2=x^3+2`$ | 9 | 168 | 7 | 42 | 210 |
| $`\mathbf F_{31},\ y^2=x^3+7`$ | 21 | 756 | 43 | 3150 | 3906 |
| $`\mathbf F_{43},\ y^2=x^3+7`$ | 31 | 2274 | 57 | 5208 | 7482 |

![Exact twist-paired fourth moments. The left panel shows that individual curve moments can differ substantially; the right shows the common equal-mixture value at each tested prime. The dashed line marks the semicircle fourth moment, not a fitted model.](twist_fourth_moment.png)

## A direct connection to 2026 Fourier-complexity research

Burstein, Iosevich and Sant [2] study additive Fourier complexity of normalized Legendre-family traces. Our $`H_u`$ family admits the same type of mechanism, with an explicit constant from Katz [3]. This section concerns the additive group of $`k`$, rather than the character group of $`E(k)`$.

Fix a nontrivial additive character $`\psi_0`$ of $`k`$, put $`F(u)=A(u)/\sqrt q`$, and use the unitary transform

```math
\widehat F(\xi)=q^{-1/2}\sum_{u\in k}F(u)\psi_0(-\xi u).
```

Let

```math
B_\xi=\sum_x\chi(g(x))\psi_0(-\xi x),\qquad
\tau=\sum_z\chi(z)\psi_0(z).
```

<a id="result-4"></a>

**Proposed Proposition 4.** One has

```math
\widehat F(0)=-1,\qquad
\widehat F(\xi)=-\frac{\chi(\xi)\tau}{q}B_\xi
\quad(\xi\ne0).
```

**Proof.** Insert the character-sum formula for $`A(u)`$. The constant term has zero transform at nonzero $`\xi`$. Setting $`z=x-u`$ in the remaining inner sum gives

```math
\sum_u\chi(x-u)\psi_0(-\xi u)
=\psi_0(-\xi x)\sum_z\chi(z)\psi_0(\xi z)
=\psi_0(-\xi x)\chi(\xi)\tau.
```

The zero coefficient follows from Proposition 2.

The quadratic Gauss sum has $`|\tau|=\sqrt q`$. Katz's mixed-character bound [3, Theorem 1.1], with a linear additive polynomial and a squarefree cubic having three geometric zeros, gives $`|B_\xi|\le3\sqrt q`$. Thus

```math
\|\widehat F\|_\infty\le3,\qquad
\|\widehat F\|_2^2=q+1-\frac{t^2}{q}\ge q-3.
```

All norms use counting measure. The lower bound uses Hasse's $`t^2\le4q`$.

<a id="result-5"></a>

**Proposed Corollary 5.** The Fourier ratio and energy-capture bound are

```math
\boxed{\frac{\sqrt{q-3}}3\le
\frac{\|\widehat F\|_1}{\|\widehat F\|_2}\le\sqrt q,}
```

```math
\boxed{|J|\ge\frac{\eta(q-3)}9}
```

for any set of additive frequencies $`J`$ capturing fraction $`\eta`$ of the total energy. Indeed, $`\|\widehat F\|_2^2\le3\|\widehat F\|_1`$, and each frequency carries at most $`9`$ units of squared energy.

This extends the Fourier-ratio calculation to the repository's full auxiliary quartic family. It supplies a representation-size obstruction for this specified Fourier model. It is not a general lower bound for recovering a secret scalar, for all learning algorithms, or for evaluating the known arithmetic function. The 2026 preprint likewise distinguishes its Fourier-profile family from a class consisting entirely of arithmetic trace functions [2, Section 6].

## Extending autocorrelation to rational two-torsion

We now remove the odd-order hypothesis. Keep $`E:y^2=g(x)`$ nonsingular in characteristic greater than three, and write

```math
G=E(k),\quad N=|G|,\quad D=E[2](k),\quad d=|D|\in\{1,2,4\}.
```

The ordinate predicate vanishes exactly on $`D`$, so $`C_E(O)=N-d`$.

For $`T=(u,v)\notin D`$, retain $`H_u`$ and introduce, for each rational root $`e`$ of $`g`$,

```math
K_{e,u}:z^2=(x-u)\frac{g(x)}{x-e}.
```

These are nonsingular elliptic curves: the cubic is squarefree because $`u`$ is distinct from every root of $`g`$.

<a id="result-6"></a>

**Proposed Theorem 6.** For every $`T=(u,v)\notin D`$,

```math
\boxed{
C_E(T)=-\varepsilon\left[
a(H_u)+\sum_{e\in k:\,g(e)=0}\chi(u-e)a(K_{e,u})
\right].
}
```

There are exactly $`d`$ elliptic traces. In particular,

```math
|C_E(T)|\le\min\{N-2d,\ 2d\sqrt q\}\qquad(T\notin D).
```

For a nonzero $`S=(e,0)\in D`$, put $`\kappa(S)=\chi(-g'(e))`$ and $`\kappa(O)=1`$. Then

```math
\boxed{f(P+S)=\kappa(S)f(P),\qquad
C_E(S)=\kappa(S)(N-d).}
```

### Descent characters and proof

The classical two-isogeny descent character is

```math
\eta_e(P)=
\begin{cases}
1,&P=O,\\[0pt]
\chi(g'(e)),&P=(e,0),\\[0pt]
\chi(x(P)-e),&\text{otherwise}.
\end{cases}
```

The trivial character and the $`\eta_e`$ are precisely the characters of $`G/2G`$. The standard square-class descent map and its exceptional torsion convention are described in [4, Section 6]. To see completeness over a finite field, each rational root gives a degree-two isogeny with dual image of index two, hence a nontrivial character. If all three roots are rational, their three characters have product one and are pairwise distinct. Finally $`|G/2G|=|G[2]|=d`$.

Fix $`T\notin D`$, and define $`F_u(O)=1`$ and $`F_u(R)=\chi(x(R)-u)`$ otherwise. The chord calculation above, with every midpoint included, gives

```math
(f*f)(T)=\sum_{P\in G}F_u(2P-T)
=d\sum_{R\in -T+2G}F_u(R).
```

Each midpoint contributes $`1`$, and inputs in $`D`$ or $`T-D`$ contribute zero. Orthogonality on $`G/2G`$ now yields

```math
(f*f)(T)=
\sum_{\eta\in\widehat{G/2G}}\eta(T)
\left[1+\sum_{R\ne O}\eta(R)\chi(x(R)-u)\right].
```

For the trivial character the bracket is $`-a(H_u)`$. For $`\eta=\eta_e`$ the bracket is

```math
1+\sum_{x\ne e}(1+\chi(g(x)))\chi((x-e)(x-u))
+\chi(g'(e))\chi(e-u).
```

The quadratic sum $`\sum_x\chi((x-e)(x-u))=-1`$ cancels the initial $`1`$. In the remaining sum, write $`g(x)=(x-e)h_e(x)`$. Away from $`e`$, remove the squared factor to obtain $`\chi((x-u)h_e(x))`$. The exceptional term restores exactly the omitted value at $`x=e`$. The bracket is therefore $`-a(K_{e,u})`$. Since $`\eta_e(T)=\chi(u-e)`$ and $`(f*f)(T)=\varepsilon C_E(T)`$, the formula follows.

The Hasse bound gives $`2d\sqrt q`$. The zero sets $`D`$ and $`D-T`$ are disjoint for $`T\notin D`$, leaving at most $`N-2d`$ nonzero products.

For $`S=(e,0)`$ the translation formula is

```math
y(P+S)=-\frac{g'(e)y(P)}{(x(P)-e)^2}.
```

Taking quadratic characters proves the covariance outside $`D`$; both sides vanish on $`D`$. Summing against $`f(P)`$ proves the two-torsion correlation formula.

### Fourier support and a concrete boundary example

The translation multipliers form a character $`\kappa:D\to\lbrace\pm1\rbrace`$. When $`f`$ is nonzero this follows by composing translations. It also holds when $`f\equiv0`$: for $`d=2`$ it is automatic, and for $`d=4`$ the product of the three nonidentity values is $`\chi(-\prod_e g'(e))=1`$, since the discriminant of a split cubic is a square. Consequently

```math
\boxed{S_E(\psi)=0\quad\text{unless}\quad\psi|_D=\kappa.}
```

Exactly $`N/d`$ characters have that restriction, so at least $`1-1/d`$ of all coefficients vanish. Additional zeros are possible. If $`G=D`$, the predicate is identically zero and all statements still hold.

For example, on $`E/\mathbf F_5:y^2=x^3+3x`$, one has $`N=10`$, $`d=2`$, and

```math
C_E((0,0))=-8,\qquad 8\gt 2\sqrt5.
```

This is a counterexample to extending the old all-nonzero-shift bound without its odd-order assumption. It is not a counterexample to the original theorem, which explicitly assumed odd order.

## Geometric interpretation and the distribution problem

### The auxiliary family is two-congruent to the original curve

Let $`r_1,r_2,r_3`$ be the roots of $`g`$. The branch sets of the two double covers are $`\lbrace r_1,r_2,r_3,\infty\rbrace`$ for $`E`$ and $`\lbrace r_1,r_2,r_3,u\rbrace`$ for $`H_u`$. Taking $`(u,0)`$ as the origin on $`H_u`$ identifies its nonzero two-torsion with the three roots. Therefore

```math
H_u[2]\simeq E[2]
```

as Galois modules. Every $`H_u(k)`$ has odd order when $`E(k)`$ does. This places the family within the classical two-congruence viewpoint [5]; it does not imply that $`H_u`$ is isogenous to $`E`$.

Over the splitting field, set

```math
\alpha=\frac{r_2-r_3}{r_2-r_1},\quad
\lambda=\alpha\frac{u-r_1}{u-r_3},\quad
z=\alpha\frac{x-r_1}{x-r_3},\quad
Z=\frac{w}{(x-r_3)^2}.
```

Then

```math
\alpha(\alpha-1)(\alpha-\lambda)Z^2=z(z-1)(z-\lambda).
```

This explicitly identifies $`H_u`$ with a quadratic twist of a Legendre family after adjoining $`E[2]`$. When $`g`$ is irreducible over $`k`$, its splitting field is $`\mathbf F_{q^3}`$. The quadratic twist and Frobenius descent cannot be discarded.

### A generic independence obstruction resolved

There is a concrete further step toward the paired-family problem. Let $`\Psi:E\to E`$ be the separable degree-three endomorphism from the CM setting, and consider the two families $`H_T`$ and $`H_{\Psi T}`$ over the function field $`\bar k(E)`$.

<a id="result-7"></a>

**Proposed Proposition 7.** These two elliptic curves over the function field are not geometrically isogenous. Their rank-two cohomology local systems cannot become isomorphic after any rank-one twist.

**Proof.** Write $`u=x(T)`$. The auxiliary $`j`$-invariant is

```math
J(T)=\frac{256(a^2-3au^2-9bu)^3}
{g(u)^2\Delta_0}.
```

At a nonzero two-torsion point $`R=(e,0)`$, the numerator inside the cube is

```math
a^2-3ae^2-9be=(a+3e^2)^2=g'(e)^2\ne0.
```

On the base curve, $`g(u)=y(T)^2`$ has valuation two at $`R`$. Thus $`J`$ has a pole of order four at each of the three nonzero geometric two-torsion points. It has finite limit $`j(E)`$ at $`O`$ and no other poles:

```math
(J)_\infty=4\sum_{R\in E[2],\ R\ne O}(R).
```

The odd-degree isogeny $`\Psi`$ acts bijectively on $`E[2]`$ and is étale. Hence $`J\circ\Psi`$ has poles at nine distinct points, six of them outside $`E[2]`$.

At any of these six new points, $`H_T`$ has a smooth quartic model and good reduction. The other family has multiplicative reduction. More explicitly, in its cubic model the coefficients $`c=g(u)`$ and $`d_0=g'(u)`$ satisfy $`v(c)=2`$ and $`v(d_0)=0`$, while

```math
\Delta(H)=16c^2\Delta_0,\qquad
c_4(H)=16(d_0^2-9uc).
```

Thus $`v(\Delta)=4`$ and $`v(c_4)=0`$, giving a multiplicative $`I_4`$ fiber. Good reduction and potentially multiplicative reduction cannot become isogenous after finite extension.

The sheaf statement is slightly stronger: at this point one projective inertia representation is trivial, while the other has nontrivial unipotent image. A scalar rank-one twist cannot change projective inertia. This is precisely the reduction-mismatch mechanism used in [7, Remark 1.7 and Lemma 3.10].

The proposition concerns the generic families. It does not say that every pair of individual finite-field fibers is nonisogenous.

### What recent equidistribution results do and do not supply

Forey, Fresán and Kowalski [6] are already cited in Article IV. Their final 2025 version provides a general framework for arithmetic Fourier transforms on commutative algebraic groups. It is valuable, but not a replacement for the project-specific hypotheses: Theorem 4.15 assumes equality of the arithmetic and geometric Tannaka groups, and the horizontal statement in Theorem 4.19 includes a uniform exceptional-character hypothesis.

Grove and Saad [7, Theorem 1.5] obtain joint Catalan moments for generic pairs of elliptic families. Proposition 7 verifies the rank-one-twist obstruction for our pair. Applying their method still requires the individual and product monodromy calculation on the elliptic parameter base, arithmetic normalization, conductor control, and a precise limiting regime. Grove [8] studies further hypergeometric moments, including restricted Legendre parameters.

Three objects must remain distinct:

- the original ordinate function $`f`$ on the elliptic group;
- its Fourier coefficients $`S_E(\psi)`$, indexed by elliptic-group characters;
- the auxiliary elliptic trace $`a(H_T)`$, indexed by a point or its coordinate.

An ordinary Sato--Tate theorem for the third object does not automatically prove a semicircle law for the second. The square-spectrum identity relates them through a Fourier transform, rather than identifying their distributions.

### Focused proof obligations for Article IV

The review found no explicit contradiction in the stated advanced claims. The remaining tasks are specific:

1. Verify convolution duality and the inversion/cup-product pairing on every Lang-cover character space, including signs and Tate normalization.
2. Check the passage from translation self-twists and the commutant calculation to the connected and full convolution groups.
3. Complete the descent argument for the diagonal projector, its middle extension, and all singular stalks.
4. Establish the absence of additional punctual constituents in every higher convolution power and the uniform rank/weight estimate.

Finite quaternion matrices, low moments, and the exact square model do not individually establish these steps. Conversely, these outstanding steps do not undermine the elementary moment and correlation proofs above.

## EDS literature and the scope of comparison

Bhakta and Shparlinski [9], published in December 2025, estimate correlations of $`\chi(\psi_n(P))`$ and $`\chi(\psi_{n+h}(P))`$ averaged over additive shifts $`h`$. Bhakta [10], published online in March 2026, studies division-polynomial character sums twisted by multiplicative functions.

These are direct additions to the context of Articles III and V. Their index regime differs from the repository's multiplicative CM orbit. In particular:

- an average over additive shifts is not the every-word property on a primitive multiplicative orbit;
- a bound for a fixed Dirichlet character can have constants depending on its modulus;
- none of these estimates automatically supplies a scalar-recovery algorithm or validates every Kummer-independence step.

The exact Hessian expression for the cubic atom gives a sharper route for further comparison than treating all division-polynomial sequences as interchangeable.

## Reproducibility and observed results

The [finite-arithmetic checker](../../computational-checks/verify_research_extensions.py) implements the elliptic group law independently of the earlier checkers. Its numerical spectral cross-check uses the full regular convolution matrix, so it includes noncyclic groups.

Run from the repository root:

~~~sh
python computational-checks/verify_research_extensions.py \
  --max-prime 43 \
  --output research/2026-11-review/extension_results.json
~~~

Python assertions must remain enabled. The recorded environment is Python 3.12.14, NumPy 2.3.5, and SymPy 1.14.0.

| Verification scope | Recorded coverage |
|:--|--:|
| All nonsingular short Weierstrass models, primes $`5`$ through $`43`$ | 7,968 |
| Odd-order models | 2,744 |
| Even-order models | 5,224 |
| Noncyclic odd-order models | 78 |
| Non-two-torsion shifts checked exactly | 265,248 |
| Nonzero two-torsion shifts checked exactly | 7,704 |
| Full-family parameter trace values on odd-order models | 93,640 |
| Model-by-model twist comparisons | 2,744 |
| Numerical full-spectrum fourth-moment cross-checks | 2,744 |

Every recorded assertion passed. The largest relative discrepancy between the numerical spectral fourth moment and its exact integer value was approximately $`3.96\times10^{-15}`$, below the stated $`5\times10^{-12}`$ tolerance. The largest observed normalized additive Fourier magnitude was approximately $`2.4667`$, below the proven bound $`3`$.

The models include isomorphic repetitions; the twist comparisons are not distinct statistically independent pairs. Exact arithmetic covers correlations, finite trace identities, parity, twist pairing, and polynomial identities. Eigenvalues and FFT coefficients are floating-point checks. The numerical tests cover prime fields only; the written arguments cover all finite fields satisfying their hypotheses.

The existing arithmetic programs were also rerun on copies: all 46 recursive Lucas prime certificates and all 35 programmed CM/EDS cases passed. These verify the named arithmetic inputs and implemented inequalities, not the entire geometric argument.

## Open questions

**First, consolidate the elementary contribution.** The natural short mathematical paper consists of the original autocorrelation proof, Theorems 3 and 6 above, and the additive Fourier corollary. Its dependencies are explicit, and its numerical checks include cases excluded by the original script coverage.

**Second, revise the CM narrative around the exact Hessian connection.** Keep the primitive secp256k1 order certificate as a specific arithmetic contribution. Use the six-twist graph framework in [1] to classify the remaining twist components and formulate the Kummer labels directly on the Hessian graph. The other five components have not been classified in this review.

**Third, address the remaining geometric distribution problem in stages.** Proposition 7 now removes the rank-one-twist obstruction for the pair at $`T`$ and $`\Psi T`$. Complete the individual and product monodromy calculations on the elliptic base, with explicit local conductors and arithmetic normalization, before claiming a joint Sato--Tate theorem. Treat the character-indexed Fourier semicircle result as its own proof task.

**Fourth, audit novelty at the level of the exact statements.** The family parametrization belongs to an established two-congruence setting, and the quotient dynamics is a Hessian map. The possible original contributions lie in the particular identities, arithmetic certificates, and their combination. This review has not established priority for those statements.

The deliverable is an additive, reviewable research supplement. The seven historical manuscripts retain their source editions; their public verification status is not silently upgraded.

## References

1. **M. Mula, F. Pintore and D. Taufer.** *The Hessian of elliptic curves as a Lattès map.* arXiv:2407.17042v3, revised 31 July 2026; accepted/in press, *Mathematics of Computation*, DOI 10.1090/mcom/4277. Original preprint: 24 July 2024. <https://arxiv.org/html/2407.17042v3>.

2. **W. Burstein, A. Iosevich and A. Sant.** *Elliptic curves, Fourier ratio, and sampling complexity.* arXiv:2607.08051v1, submission metadata 9 July 2026; preprint. The HTML manuscript carries an internal date of 24 August 2026. <https://arxiv.org/abs/2607.08051>; <https://arxiv.org/html/2607.08051v1>.

3. **N. M. Katz.** *Estimates for mixed character sums.* *Geometric and Functional Analysis* 18 (2008), 1251--1269. DOI 10.1007/s00039-008-0683-6. Theorem 1.1. <https://web.math.princeton.edu/~nmk/charsum15.pdf>.

4. **J. E. Cremona and T. A. Fisher.** *On the equivalence of binary quartics.* *Journal of Symbolic Computation* 44 (2009), 673--682. Section 6. <https://www.dpmms.cam.ac.uk/~taf1000/papers/quarticequiv.pdf>.

5. **K. Rubin and A. Silverberg.** *Mod 2 representations of elliptic curves.* *Proceedings of the American Mathematical Society* 129 (2001), 53--57. <https://arxiv.org/abs/math/9901157>.

6. **A. Forey, J. Fresán and E. Kowalski.** *Arithmetic Fourier transforms over finite fields: generic vanishing, convolution, and equidistribution.* arXiv:2109.11961v6, final corrections 8 September 2025; accepted in *Astérisque*. Already cited in the repository's Article IV. Theorems 4.15 and 4.19. <https://arxiv.org/pdf/2109.11961>.

7. **B. Grove and H. Saad.** *Hypergeometric distributions and joint families of elliptic curves.* *Research in the Mathematical Sciences* 12, 74 (2025), published 21 September 2025. DOI 10.1007/s40687-025-00554-2. <https://link.springer.com/article/10.1007/s40687-025-00554-2>.

8. **B. Grove.** *Hypergeometric moments and Hecke trace formulas.* *The Ramanujan Journal* 69, 99 (2026), published 6 April 2026. DOI 10.1007/s11139-026-01372-y. <https://link.springer.com/article/10.1007/s11139-026-01372-y>.

9. **S. Bhakta and I. E. Shparlinski.** *On the correlations between character sums of division polynomials under shifts.* *The Ramanujan Journal* 68, 114 (2025), published 5 December 2025. DOI 10.1007/s11139-025-01292-3. <https://link.springer.com/article/10.1007/s11139-025-01292-3>.

10. **S. Bhakta.** *Character sums of division polynomials twisted by multiplicative functions.* *Canadian Mathematical Bulletin*, published online 25 March 2026. DOI 10.4153/S000843952610191X. <https://doi.org/10.4153/S000843952610191X>.

## Provenance and reuse

This supplement continues the repository's human-directed, substantially AI-developed research process. The proofs and computations were checked through separate derivations and programs during this review, but all reviewers in this workflow were AI systems. This does not constitute independent human specialist certification. No institutional affiliation is claimed.

The prose and mathematical supplement follow the repository's CC BY 4.0 license. The new Python programs follow its MIT license. See the repository's LICENSE, LICENSING.md, and computational-checks/LICENSE for the complete terms.
