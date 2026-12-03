# Individual moments and a proposed semicircle theorem

*Exact twist asymmetry, rational two-torsion, and all fixed higher moments*

**Research supplement 10** · 29 November 2026; revised 2 December 2026

**Curator** Louis Desbiens\
**Mathematical development** OpenAI’s ChatGPT\
**Status** Proposed results awaiting independent specialist review\
**Source edition** [`4393387`](https://github.com/desbiensl/AI_Developed_Finite_Field_Mathematics/tree/4393387) · CC BY 4.0

## Abstract

A weighted trace identity gives the difference between the fourth Fourier moments of a curve and its quadratic twist. Local monodromy bounds the correction and yields an individual fourth-moment limit for the allowed characters. A separate convolution argument gives Catalan limits for all fixed even moments, vanishing limits for the odd moments, and uniform compact support. Together these yield a proposed semicircle law for each allowed spectrum, for both signs of the quadratic character at $`-1`$ and every rational two-torsion order in characteristic greater than three. An additional elementary argument proves exact congruences for every even moment and a characteristic-polynomial certificate for the compressed signed matrix.

**Keywords** elliptic Fourier transform, quadratic characters, torsion, Catalan moments, semicircle law.

## Individual fourth moments and higher moments

The 28 November note established a paired fourth-moment limit. The individual twist difference and the higher moments require two further arguments.

1. **Individual fourth moments.** An exact twist-difference formula involves weighted correlations of the auxiliary elliptic traces. Their local monodromy gives a uniform square-root cancellation estimate. Each individual allowed spectrum consequently has fourth moment tending to two, with an explicit error.
2. **All fixed higher moments.** A detailed application of the published elliptic-convolution framework identifies the geometric group and handles the arithmetic scalar on every two-torsion sector. It gives the Catalan even moments, vanishing limiting odd moments, and a pointwise bound for every rational two-torsion order.
3. **A proposed semicircle theorem.** The compact support and all-moment estimates imply an individual allowed-spectrum semicircle law. The full spectrum has an additional forced zero atom when rational two-torsion is present.

The historical Article IV already proposed a Catalan-moment argument for odd group order with $`q\equiv3\pmod4`$. The present argument extends this treatment to both signs of $`\chi(-1)`$ and all $`d=1,2,4`$, with the arithmetic sector issue treated explicitly.

The weighted-correlation proof of the individual fourth-moment limit is logically independent of the later convolution-group argument. This provides two different mathematical routes to that limit.

## Definitions and normalizations

Let $`k=\mathbf F_q`$ have characteristic greater than three, and let

```math
E:y^2=g(x)=x^3+ax+b,\qquad -4a^3-27b^2\ne0.
```

Write

```math
G=E(k),\quad N=\lvert G\rvert,\quad t=q+1-N,\quad
D=E[2](k),\quad d=\lvert D\rvert\in\lbrace1,2,4\rbrace,
```

```math
m=N/d,\qquad s=q+1-d,\qquad n=N-d=s-t,\qquad
\varepsilon=\chi(-1).
```

Here $`m`$ counts quotient-group elements, $`s`$ counts smooth auxiliary parameters, and $`n`$ counts points where the ordinate predicate is nonzero. They are different quantities.

Extend the quadratic character by $`\chi(0)=0`$, and define

```math
f(O)=0,\quad f(P)=\chi(y(P)),\quad
S_E(\psi)=\sum_{P\in G}f(P)\psi(P),
```

```math
C_E(T)=\sum_{P\in G}f(P)f(P+T),\qquad
M_{2r}(E)=\frac1N\sum_{\psi\in\widehat G}\lvert S_E(\psi)\rvert^{2r}.
```

For $`S=(e,0)\in D`$, put $`\kappa(S)=\chi(-g'(e))`$, and set $`\kappa(O)=1`$. The elementary translation identity from [1] is

```math
f(P+S)=\kappa(S)f(P).
```

When $`f`$ is not identically zero, this identity makes $`\kappa`$ a character. The same conclusion holds in the zero-function cases: it is automatic for $`d\le2`$, while for $`d=4`$ the root identity $`\prod_{e:g(e)=0}\chi(-g'(e))=1`$ gives the required character relation on the three nonidentity elements. The translation identity forces the Fourier transform to vanish outside

```math
\mathscr A_\kappa=
\lbrace\psi\in\widehat G:\psi(S)=\kappa(S),\ \forall S\in D\rbrace.
```

This **allowed character set** has size $`m=N/d`$. It includes any additional zero coefficient inside it; conditioning on actual nonzero coefficients would define a different finite measure.

Set $`\gamma=1`$ if $`\varepsilon=1`$ and $`\gamma=-i`$ if $`\varepsilon=-1`$. The coefficients $`\gamma S_E(\psi)`$ are real. We use two scales:

```math
X_E(\psi)=\frac{\gamma S_E(\psi)}{\sqrt{dq}},\qquad
Y_E(\psi)=\frac{\gamma S_E(\psi)}{\sqrt{dn}}\quad(n\gt 0).
\qquad\text{(1)}
```

The $`X`$ scale is convenient for the uniform higher-moment bounds. The $`Y`$ scale has exact variance one on each individual allowed spectrum. Both have mean zero, and

```math
\mathbb E_{\mathscr A_\kappa}X_E^2=\frac nq,
\qquad \mathbb E_{\mathscr A_\kappa}Y_E^2=1.
\qquad\text{(2)}
```

Hasse's bound gives $`n=q+O(\sqrt q)`$ uniformly for $`d\le4`$. If $`n=0`$, the entire observable is zero and the unit-variance scale does not exist; the $`X`$ scale and all unnormalized identities remain defined. Such cases cannot occur for $`q\gt 9`$.

## The exact difference between the two fourth moments

Let $`E^{(\delta)}:y^2=x^3+\delta^2ax+\delta^3b`$ for a nonsquare $`\delta`$. Its trace is $`-t`$ and its rational two-torsion order is also $`d`$.

Retain the auxiliary objects from [1]:

```math
U=\lbrace u\in k:g(u)\ne0\rbrace,\quad h(u)=\chi(g(u)),\quad
H_u:w^2=(x-u)g(x),\quad A(u)=q+1-\lvert H_u(k)\rvert.
```

For $`S=(e,0)\ne O`$ define

```math
\tau_S(u)=e+\frac{g'(e)}{u-e},\qquad
B_S(u)=\kappa(S)A(\tau_S(u)),
```

and set $`\tau_O=\mathrm{id}`$, $`B_O=A`$. Put $`F(u)=\sum_{S\in D}B_S(u)`$. The earlier elementary identity says $`C_E(u,v)=-\varepsilon F(u)`$ when $`v\ne0`$.

Define the weighted corrections

```math
W_S(E)=\sum_{u\in U}h(u)A(u)B_S(u),\qquad S\in D,
\qquad\text{(3)}
```

```math
J_0(E)=\sum_{u\in U}h(u)(A(u)^2-q),\qquad
\mathcal J(E)=J_0(E)+\sum_{S\in D,\ S\ne O}W_S(E).
\qquad\text{(4)}
```

Since $`\sum_Uh=-t`$, one has $`W_O=-qt+J_0`$. Every $`W_S`$, $`J_0`$, and $`\mathcal J`$ changes sign under quadratic twisting, with parameters and root labels transported by multiplication by $`\delta`$.

<a id="result-1"></a>

**Proposed Theorem 1.** For every curve in the stated setting,

```math
\Delta_4(E):=M_4(E)-M_4(E^{(\delta)})
=-4dst+2d\sum_{S\in D}W_S(E),
\qquad\text{(5)}
```

or equivalently

```math
\boxed{\Delta_4(E)=-2d(2s+q)t+2d\mathcal J(E).}
\qquad\text{(6)}
```

**Proof.** The torsion transformation preserves $`h`$, since

```math
g(\tau_{(e,0)}(u))=\frac{g'(e)^2g(u)}{(u-e)^4}.
```

Changing variables in the weighted Gram product therefore gives

```math
\sum_{u\in U}h(u)B_S(u)B_T(u)=W_{S+T}(E).
```

There are $`d`$ ordered pairs with a specified sum in $`D`$, so

```math
\sum_{u\in U}h(u)F(u)^2=d\sum_{S\in D}W_S(E).
```

Above corresponding parameters, $`E`$ and its twist have multiplicities $`1+h(u)`$ and $`1-h(u)`$, while their $`F`$ arrays agree. On $`D`$, each squared correlation is $`(N-d)^2`$. Parseval gives $`M_4(E)=\sum_TC_E(T)^2`$. Subtracting the two identities yields

```math
\Delta_4(E)=d\bigl((s-t)^2-(s+t)^2\bigr)
+2\sum_{u\in U}h(u)F(u)^2.
```

This proves (5); substituting $`W_O=-qt+J_0`$ proves (6).

## Bounding the weighted corrections

<a id="result-2"></a>

**Proposed Theorem 2.** The following estimates are uniform in the curve and finite field:

```math
\lvert W_S(E)\rvert\le8q^{3/2},\qquad
\lvert J_0(E)\rvert\le6q^{3/2},\qquad
\lvert\mathcal J(E)\rvert\le(8d-2)q^{3/2}.
\qquad\text{(7)}
```

Consequently

```math
\boxed{\lvert\Delta_4(E)\rvert
\le2d(2s+q)\lvert t\rvert+2d(8d-2)q^{3/2}
\le(16d^2+8d)q^{3/2}.}
\qquad\text{(8)}
```

**Proof.** Let $`\mathscr U`$ be the open complement in $`\mathbf P^1_k`$ of the three geometric roots of $`g`$ and the point at infinity. It has four geometric punctures, regardless of the splitting of $`g`$. The smooth family $`H_u`$ gives a rank-two lisse sheaf $`\mathcal V`$ of weight one with trace $`A(u)`$. Its local models, checked explicitly in [1], have tame unipotent inertia at each finite root and scalar quadratic inertia $`-I`$ at infinity.

For reference, the finite-root cubic model is

```math
Y^2=X^3+g'(u)X^2+3u g(u)X+g(u)^2.
```

Its discriminant is $`16g(u)^2\Delta_0`$, where $`\Delta_0=-4a^3-27b^2`$, and its $`c_4`$ is $`16(g'(u)^2-9ug(u))`$. At a root, the discriminant has valuation two and $`c_4`$ is a unit, giving type $`I_2`$. At infinity, putting $`v=1/u`$ gives

```math
(vw)^2=-v(1-vx)g(x),
```

a ramified quadratic twist of a family with good reduction. These are the local inputs, rather than an assumption about global monodromy.

The rank-one Kummer sheaf $`\mathcal L_g`$ with trace $`h(u)`$ has quadratic inertia $`-1`$ at **all four** punctures: the finite zeros are simple and the pole at infinity has order three.

For a nonzero $`S=(e,0)`$, consider

```math
\mathcal T_e=\mathcal L_g\otimes\mathcal V\otimes\tau_e^*\mathcal V.
```

It is tame, of rank four and weight two. The map $`\tau_e`$ exchanges infinity with $`e`$ and exchanges the other two roots. The local signs are therefore:

| Puncture | Unweighted tensor | After the Kummer twist |
| --- | --- | --- |
| Infinity or $`e`$ | Minus a unipotent operator | A unipotent operator |
| Either other geometric root | A unipotent operator | Minus a unipotent operator |

The previous unweighted proof at infinity cannot be reused without this sign change. At either of the other roots, an inertia element acts as $`-U`$ with $`U`$ unipotent; its difference from the identity is invertible. Thus the geometric coinvariants vanish, and $`H_c^2(\mathscr U_{\bar k},\mathcal T_e)=0`$. The roots used here need not be rational. Also $`H_c^0=0`$, and the tame Euler-characteristic formula gives

```math
\chi_c=4(2-4)=-8,\qquad \dim H_c^1=8.
```

The trace formula and Deligne's weight bound [4] bound each of the eight eigenvalues by $`q^{3/2}`$. The sign $`\kappa(S)`$ has absolute value one. This proves the first bound for nonzero $`S`$.

For $`W_O`$, use $`\mathcal L_g\otimes\mathcal V^{\otimes2}`$. Its inertia at infinity is $`-I`$, so the same argument applies. To sharpen the diagonal, use

```math
\mathcal V^{\otimes2}=\mathop{\mathrm{Sym}}\nolimits^2\mathcal V\oplus\mathbf Q_\ell(-1).
```

The symmetric-square trace is $`A(u)^2-q`$. The rank-three sheaf $`\mathcal L_g\otimes\mathop{\mathrm{Sym}}\nolimits^2\mathcal V`$ has zero geometric coinvariants and is tame on the same four-punctured line. Its $`H_c^1`$ has dimension six, proving the bound for $`J_0`$. Summation gives the bound for $`\mathcal J`$. Finally use $`\lvert t\rvert\le2\sqrt q`$ and $`s\le q`$ in (6).

This proof uses the trace formula, the tame Euler-characteristic formula, and weights. It does not depend on the convolution group identified later.

## The individual fourth-moment limit

Let $`\mathcal Z(E)`$ be the unweighted correction from [1]. It satisfies

```math
M_4(E)+M_4(E^{(\delta)})=2d\bigl(s(2s+d)+\mathcal Z(E)\bigr),
\qquad \lvert\mathcal Z(E)\rvert\le8(d-1)q^{3/2}.
```

Combining this with (6) gives the exact individual identity

```math
\boxed{M_4(E)=d\bigl(s(2s+d)-(2s+q)t+\mathcal Z(E)+\mathcal J(E)\bigr).}
\qquad\text{(9)}
```

For odd group order, $`d=1`$, $`s=q`$, and the formula becomes particularly simple:

```math
\boxed{M_4(E)=2q^2+q-3qt+J_0(E),\qquad
\lvert J_0(E)\rvert\le6q^{3/2}.}
\qquad\text{(10)}
```

<a id="result-3"></a>

**Proposed Corollary 3.** Suppose $`n=N-d\gt 0`$. On the individual allowed spectrum at exact unit variance,

```math
\mathbb E Y_E^4
=2+\frac{ds+(2n-q)t+\mathcal R(E)}{n^2},\qquad
\mathcal R(E)=\mathcal Z(E)+\mathcal J(E),
\qquad\text{(11)}
```

and

```math
\boxed{\left|\mathbb E Y_E^4-2\right|
\le\frac{ds+\lvert2n-q\rvert\lvert t\rvert+(16d-10)q^{3/2}}{n^2}.}
\qquad\text{(12)}
```

In particular $`\mathbb E Y_E^4=2+O(q^{-1/2})`$ uniformly, without twist averaging.

**Proof.** Equation (9), with $`n=s-t`$, is equivalent to

```math
M_4(E)/d=2n^2+ds+(2n-q)t+\mathcal R(E).
```

The allowed fourth moment is $`M_4(E)/(dn^2)`$, and $`\lvert\mathcal R\rvert\le(16d-10)q^{3/2}`$. This proves the finite bound. Hasse's estimate makes $`n/q\to1`$ uniformly.

The remainder is essential. Over $`\mathbf F_{11}`$ with nonsquare $`\delta=2`$, both $`y^2=x^3+1`$ and $`y^2=x^3+x`$ have $`t=0`$, $`N=12`$, and $`d=2`$. Their fourth-moment differences are respectively $`-256`$ and $`0`$. Thus the difference need not vanish when the elliptic trace vanishes.

## What the sixth moment adds

The previous compression gives an $`m`$ by $`m`$ matrix $`K`$ with zero diagonal, off-diagonal signs, and $`K^{\mathsf T}=\varepsilon K`$, whose scaled eigenvalues $`dK`$ are the allowed Fourier coefficients. Put

```math
H=KK^{\mathsf T},\qquad R=H-(m-1)I,\qquad
Q=\frac1m\mathop{\mathrm{tr}}\nolimits(H^2)=M_4(E)/d^3.
```

The diagonal of $`R`$ is zero. All even moments satisfy the exact finite identity

```math
M_{2r}(E)=\frac{d^{2r-1}}m\mathop{\mathrm{tr}}\nolimits(H^r).
\qquad\text{(13)}
```

Signed translations on $`G/D`$ commute with $`H`$ and act transitively on its coordinates. All diagonal entries of $`H^r`$ are therefore the same integer. Consequently $`Q_r=\mathop{\mathrm{tr}}\nolimits(H^r)/m`$ is an integer and

```math
d^{2r-1}\mid M_{2r}(E)\qquad(r\ge1).
```

This exact divisibility holds in every degree, independently of the asymptotic argument.

<a id="result-4"></a>

**Proposed Proposition 4.** If $`T_3=\mathop{\mathrm{tr}}\nolimits(R^3)/m`$, then

```math
M_6(E)=d^5\bigl(3(m-1)Q-2(m-1)^3+T_3\bigr).
\qquad\text{(14)}
```

At the $`X`$ scale, write $`v=n/q`$, $`\nu_j=\mathbb E X_E^j`$, and

```math
\theta_3=\frac{d^3}{q^3m}\mathop{\mathrm{tr}}\nolimits(R^3),\qquad
\theta_4=\frac{d^4}{q^4m}\mathop{\mathrm{tr}}\nolimits(R^4).
```

Expanding powers of $`(m-1)I+R`$ gives exactly

```math
\nu_6=3v\nu_4-2v^3+\theta_3,
\qquad\text{(15)}
```

```math
\nu_8=4v\nu_6-6v^2\nu_4+3v^4+\theta_4.
\qquad\text{(16)}
```

Since $`v\to1`$ and $`\nu_4\to2`$, the Catalan limits $`\nu_6\to5`$ and $`\nu_8\to14`$ require $`\theta_3\to1`$ and $`\theta_4\to3`$. The triangle term in (15) has a main contribution. Declaring all off-diagonal triple correlations negligible would incorrectly give the sixth-moment limit four. The argument below supplies the structure responsible for these nonzero residual limits.

## The convolution framework and its hypotheses

This section uses geometric convolution on the elliptic curve, not a Sato--Tate theorem for the auxiliary parameter $`u`$. The character variable $`\psi\in\widehat{E(k)}`$ and the parameter variable $`u\in U`$ define different averaging problems.

Let $`j:U_E\to E`$ denote the inclusion of the complement $`U_E`$ of the four geometric two-torsion points. Work over an algebraic closure with $`\overline{\mathbf Q}_\ell`$ coefficients, $`\ell\ne\mathop{\mathrm{char}}\nolimits(k)`$, and set

```math
\mathcal A=j_{!*}\mathcal K_y[1].
```

The underlying rank-one Kummer system has local monodromy $`-1`$ at all four geometric two-torsion points. It remains ramified after any unramified rank-one twist, so neither it nor its dual has global invariants. After the shift, global cohomology is concentrated in degree zero. Thus $`\mathcal A`$ has property P, is geometrically simple, has generic rank one, and has Euler characteristic four.

The inputs from Collas--Dettweiler--Reiter--Sawin [3, Section 1.2] are precise:

- Proposition 1.2.2 gives the semisimple property-P convolution category, its fiber functor $`H^0`$, unit $`\delta_O`$, and dual $`[-1]^*D`$.
- Lemma 1.2.4 gives the rank identity

```math
\mathop{\mathrm{rk}}\nolimits(\mathcal K*\mathcal L)
=\mathop{\mathrm{rk}}\nolimits(\mathcal K)\chi(\mathcal L)
+\chi(\mathcal K)\mathop{\mathrm{rk}}\nolimits(\mathcal L).
\qquad\text{(17)}
```

- Lemma 1.2.5 identifies objects with finite convolution group as sums of torsion-point skyscrapers. The proof of Lemma 1.2.6 relates the connected-component commutant to translation self-twists.

These statements are made over an arbitrary algebraically closed field with $`\ell`$ different from its characteristic. The paper's later switch to complex topology occurs after these lemmas. No characteristic-zero-only assertion is being imported here.

Weights, middle-extension stalk bounds, and proper-pushforward purity use [4] and the perverse formalism reviewed in [5, Appendix A]. The arithmetic semisimplicity and purity statement of [5, Theorem 3.33] applies to the normalized geometrically simple object below and its generated category. A general equidistribution theorem is not used to bypass the example's arithmetic component.

### Identifying the geometric group

The double cover $`C:z^4=g(x)\to E`$, with $`y=z^2`$, is a smooth genus-three curve after completion, branched at $`E[2]`$. For a geometric root $`e`$, choose $`c_e^2=-g'(e)`$. The map

```math
\sigma_e(x,z)=\left(e+\frac{g'(e)}{x-e},\frac{c_ez}{x-e}\right)
```

lifts translation by $`(e,0)`$ and squares to the deck involution $`z\mapsto-z`$. The eight lifts form $`Q_8`$. On

```math
V=H^1(C)^-=H^0(E,\mathcal A)
```

the center acts by $`-I`$, so $`V=\rho\otimes W`$, where $`\rho`$ is the faithful two-dimensional quaternion representation and $`\dim W=2`$.

Let $`\mathcal H`$ be the geometric convolution group. The translation stabilizer of $`\mathcal A`$ is exactly $`E[2]`$: the lifts give one inclusion, and preservation of the singular set gives the other. A stabilizing translation gives an object $`\delta_T`$ in the generated category and a finite character $`\epsilon_T`$ of $`\mathcal H`$. Its lift operator satisfies

```math
A_T h=\epsilon_T(h)hA_T.
```

Therefore $`\mathcal H^\circ`$ centralizes the quaternion action and acts only on $`W`$.

The representation $`\mathop{\mathrm{End}}\nolimits_{\mathcal H^\circ}(V)`$ factors through a finite group. The finite-object lemma makes it a sum of torsion-skyscraper characters. Simplicity gives multiplicity one exactly for stabilizing translations. There are four, hence

```math
\dim\mathop{\mathrm{End}}\nolimits_{\mathcal H^\circ}(V)=4.
```

Since this endomorphism space is $`\mathop{\mathrm{End}}\nolimits(\rho)\otimes\mathop{\mathrm{End}}\nolimits_{\mathcal H^\circ}(W)`$, the latter factor consists of scalars. The connected reductive group consequently acts irreducibly on $`W`$.

Choose $`\zeta^2=-1`$ geometrically and let $`\nu(x,z)=(x,\zeta z)`$ lift inversion. On $`V`$, $`J=\nu^*`$ has $`J^2=-I`$ and commutes with $`Q_8`$. If $`\Omega`$ is cup product, then

```math
b(v,w)=\Omega(v,Jw)
```

is nondegenerate and symmetric. This is the convolution selfduality form: on the addition fiber over $`O`$, evaluation pairs the fibers at $`P`$ and $`-P`$, and the lift identifies that evaluation with cup product composed with $`J`$. Thus it is $`\mathcal H`$-invariant. Quaternionic invariance writes it as the tensor product of alternating forms on $`\rho`$ and $`W`$.

It follows that $`\mathcal H^\circ`$ embeds in $`SL(W)`$. A proper connected reductive subgroup of $`SL_2`$ cannot act irreducibly in dimension two, so $`\mathcal H^\circ=SL_2`$.

The normalizer of $`I\otimes SL_2`$ in this orthogonal group is

```math
(SL_2\times SL_2)/\langle(-I,-I)\rangle.
```

Indeed, remove an inner automorphism of the second factor; the remaining operator centralizes it, and preservation of the product form makes its first-factor determinant one. The self-twist relations make the projective first-factor image centralize the projective quaternion group, a Klein four group. Its centralizer in $`PGL_2`$ is that same Klein four group. The four distinct characters $`\epsilon_T`$ force the image to have at least four elements. Thus

```math
\boxed{\mathcal H=(Q_8\times SL_2)/\langle(-1,-I)\rangle.}
\qquad\text{(18)}
```

This is the convolution group; the original rank-one local system still has ordinary local monodromy of order two. These are different uses of the word monodromy.

### Arithmetic normalization for both signs

Put $`c=-\gamma/\sqrt q`$, so $`c^2=\varepsilon/q`$, and define

```math
\mathcal M=\mathcal A\otimes\mathop{\mathrm{const}}\nolimits(c).
```

Its trace function is $`\gamma f/\sqrt q`$ and its weight is zero. Frobenius satisfies $`FJ=\varepsilon JF`$, while cup product has multiplier $`q`$. Therefore

```math
b(Fv,Fw)=\varepsilon q\,b(v,w).
```

Normalized Frobenius preserves $`b`$ and normalizes $`\mathcal H`$. Consequently it factors as $`A_0\otimes B_0`$, with $`A_0,B_0\in SL_2`$ and $`A_0`$ normalizing $`Q_8`$. This calculation uses the untwisted fiber $`V`$; it does not assume that every finite-group character has a square root or that the odd-order Lang-cover construction extends unchanged to even-order groups.

The normalizer of $`Q_8`$ in $`SL_2`$ is the binary octahedral group. The following elementary coset table checks the arithmetic dependence on rational two-torsion:

| Frobenius permutation of nonzero two-torsion | $`d`$ | Traces in the eight-element finite coset |
| --- | --- | --- |
| Three-cycle | 1 | Four $`+1`$, four $`-1`$ |
| Transposition | 2 | Two $`+\sqrt2`$, two $`-\sqrt2`$, four zeros |
| Identity | 4 | One $`+2`$, one $`-2`$, six zeros |

Representatives are $`(1+I+J+K)/2`$, $`(1+I)/\sqrt2`$, and $`1`$ in unit quaternions. For $`r\ge1`$, the average $`2r`$th power in the finite coset is $`d^{r-1}`$. The next section proves a sharper allowed-spectrum estimate directly from a square sector, rather than relying only on this table.

## The square sector and its arithmetic scalar

In $`\rho\otimes\rho`$, the four one-dimensional characters of $`Q_8/\lbrace\pm1\rbrace`$ occur once. The invariant line is $`\bigwedge^2\rho`$. Let $`\mathcal B`$ be the corresponding summand of $`\mathcal M*\mathcal M`$.

It is Frobenius-stable, has Tannakian dimension four, and its Frobenius on $`W\otimes W`$ is exactly $`B_0\otimes B_0`$, because $`\det A_0=1`$.

The torsion labels can be fixed explicitly. Identify $`\rho\otimes\rho`$ with $`\mathop{\mathrm{End}}\nolimits(\rho)`$ using its invariant alternating form. The invariant line is the scalar identity, and the line indexed by nonzero $`S`$ is spanned by $`\rho(\sigma_S)`$. Conjugation by $`\sigma_T`$ acts on it through the commutator character $`e_2(T,S)`$, the two-Weil pairing. Equivalently, the self-twist relation identifies this line with the finite character attached to $`\delta_S`$. Thus the sector with this label is geometrically $`\delta_S*\mathcal B`$, not a translate with an unspecified torsion label.

Their ranks are equal by translation. Formula (17) gives rank eight for $`\mathcal M*\mathcal M`$, hence

```math
\chi(\mathcal B)=4,\qquad\mathop{\mathrm{rk}}\nolimits(\mathcal B)=2.
\qquad\text{(19)}
```

There is an arithmetic point that a geometric isomorphism alone does not settle. Each sector has two simple constituents, so an unspecified scalar on its punctual part need not automatically describe its nonpunctual part. Here the factorization $`F=A_0\otimes B_0`$ does settle it: on a rational character line of $`\rho\otimes\rho`$, $`A_0\otimes A_0`$ acts by one scalar $`a_S`$, multiplying the **whole** $`W\otimes W`$ block.

There is a direct calculation of this scalar. If $`S=(e,0)`$ is rational, the lift coefficient satisfies

```math
c_e^q/c_e=(-g'(e))^{(q-1)/2}=\kappa(S).
```

Frobenius therefore conjugates the lift operator by $`F_{\mathcal M}A_SF_{\mathcal M}^{-1}=\kappa(S)A_S`$. Under the preceding identification with $`\mathop{\mathrm{End}}\nolimits(\rho)`$, $`A_0\otimes A_0`$ acts by conjugation. Its eigenvalue on the $`S`$-line is exactly $`\kappa(S)`$, while on the identity line it is one. This determines $`a_S`$ on the entire sector.

The punctual constituent provides a separate normalization check. On the addition fiber $`P+(S-P)=S`$, the raw Kummer product is geometrically constant with Frobenius scalar $`\varepsilon\kappa(S)`$. For $`S=(e,0)`$,

```math
y(P)y(S-P)=\frac{g'(e)y(P)^2}{(x(P)-e)^2};
```

for $`S=O`$ the product is $`-y(P)^2`$. Multiplying by $`c^2=\varepsilon/q`$ leaves $`\kappa(S)/q`$. Top compactly supported cohomology contributes $`q`$, so the unique punctual $`\delta_S`$ constituent has eigenvalue $`\kappa(S)`$. Since $`B_0\in SL_2`$, its action on the invariant line of $`W\otimes W`$ is one, agreeing with the direct scalar calculation.

Write $`b(T)=t_{\mathcal B}(T)`$. Nonrational sectors are permuted by Frobenius and contribute zero trace at rational points. We obtain

```math
\boxed{\frac{C_E(T)}q=\sum_{S\in D}\kappa(S)b(T-S).}
\qquad\text{(20)}
```

Fourier transformation gives

```math
\frac{\lvert S_E(\psi)\rvert^2}q
=d\,\mathbf1_{\mathscr A_\kappa}(\psi)\widehat b(\psi).
\qquad\text{(21)}
```

In particular $`\widehat b(\psi)=X_E(\psi)^2`$ on the allowed set. This is the bridge from the geometric square sector to the finite spectra, including the even-order cases.

## All fixed moments and compact support

Let $`C_r=\binom{2r}{r}/(r+1)`$ be the Catalan number and let $`\nu_j(E)=\mathbb E_{\mathscr A_\kappa}X_E^j`$.

<a id="result-5"></a>

**Proposed Theorem 5.** For every nonsingular curve in the setting above and every character $`\psi`$,

```math
\boxed{\lvert S_E(\psi)\rvert\le2\sqrt{dq},}
\qquad\text{(22)}
```

and for every integer $`r\ge1`$,

```math
\boxed{\left|\nu_{2r}(E)-C_r\right|
\le\frac{2rd\,4^{r-1}}{\sqrt q}.}
\qquad\text{(23)}
```

For $`r\ge0`$,

```math
\boxed{\left|\nu_{2r+1}(E)\right|
\le\frac{\sqrt d\,(2r+1)4^r}{\sqrt q}.}
\qquad\text{(24)}
```

The mean is exactly zero. If $`\varepsilon=-1`$, all odd moments are exactly zero. If $`\varepsilon=1`$, an error estimate is needed; finite odd moments need not vanish.

**Proof of support.** The pure weight-zero object $`\mathcal B`$ has property P. For any Lang character sheaf $`\mathcal L_\psi`$, proper cohomology $`H^0(E_{\bar k},\mathcal B\otimes\mathcal L_\psi)`$ is pure of weight zero and has dimension four. Its Frobenius trace is $`\widehat b(\psi)`$, so $`\lvert\widehat b(\psi)\rvert\le4`$. On the allowed set, (21) identifies it with the nonnegative number $`X_E(\psi)^2`$. Thus $`\lvert X_E\rvert\le2`$. Outside that set, $`S_E`$ is zero.

**Proof of even moments.** The geometric representation of $`\mathcal B^{*r}`$ is $`W^{\otimes2r}`$ with trivial finite factor. Its only one-dimensional character is the unit; hence its only punctual constituents are supported at $`O`$. Their multiplicity is

```math
\dim(W^{\otimes2r})^{SL_2}
=\binom{2r}{r}-\binom{2r}{r-1}=C_r.
```

Arithmetic Frobenius acts as $`B_0^{\otimes2r}`$ and acts trivially on these invariants. Their contribution is therefore exactly $`C_r`$, with eigenvalue $`+1`$ on each copy. No unspecified phase or nonzero torsion punctual contribution remains.

The rank formula gives

```math
\mathop{\mathrm{rk}}\nolimits(\mathcal B^{*r})=2r4^{r-1}.
```

Proper convolution preserves purity and property P makes the convolution perverse. A nonpunctual pure weight-zero middle extension on a curve has its stalk in degree $`-1`$, of dimension at most the generic rank and of weights at most $`-1`$. Its contribution at a rational point consequently has absolute value at most the rank divided by $`\sqrt q`$.

Projection onto the allowed character coset, together with (21), gives the exact identity

```math
\nu_{2r}(E)=\sum_{S\in D}\kappa(S)t_{\mathcal B^{*r}}(S).
\qquad\text{(25)}
```

Only $`S=O`$ supplies the punctual term $`C_r`$. Summing the rank bounds at the $`d`$ points proves (23).

**Proof of odd moments.** Write $`Z_\psi=\gamma S_E(\psi)/\sqrt q`$. It is zero off the allowed set and equals $`\sqrt d\,X_E(\psi)`$ on it. Fourier inversion gives

```math
\nu_{2r+1}(E)=\sqrt d\,t_{\mathcal M*\mathcal B^{*r}}(O).
\qquad\text{(26)}
```

Its geometric representation is $`\rho\otimes W^{\otimes(2r+1)}`$, with no $`SL_2`$ invariants and hence no punctual constituents. Its generic rank is $`(2r+1)4^r`$, including $`r=0`$. The same weight estimate proves (24). Finally $`f(-P)=\varepsilon f(P)`$ pairs opposite spectral values when $`\varepsilon=-1`$, making all odd moments vanish exactly in that case.

The constants are deliberately conservative. For the first few even moments, (23) gives:

| Moment | Limit | Explicit error at scale $`\sqrt{dq}`$ |
| --- | --- | --- |
| Second | 1 | Exact value $`n/q`$ |
| Fourth | 2 | $`16d/\sqrt q`$ |
| Sixth | 5 | $`96d/\sqrt q`$ |
| Eighth | 14 | $`512d/\sqrt q`$ |
| Tenth | 42 | $`2560d/\sqrt q`$ |
| Twelfth | 132 | $`12288d/\sqrt q`$ |

The bound is uniform for each fixed moment order. Its constant grows with that order; no statement for a moment order growing arbitrarily with $`q`$ is intended.

### Exact unit variance on each curve

For $`n\gt 0`$, $`Y_E=\sqrt{q/n}\,X_E`$. Therefore

```math
\left|\mathbb E Y_E^{2r}-C_r\right|
\le\left(\frac qn\right)^r\frac{2rd4^{r-1}}{\sqrt q}
+C_r\left|\left(\frac qn\right)^r-1\right|.
\qquad\text{(27)}
```

Odd moments have the analogous factor $`(q/n)^{(2r+1)/2}`$. Hasse's bound makes every fixed moment converge uniformly at order $`q^{-1/2}`$ also at exact individual unit variance. Equation (12) is a separate, more arithmetic fourth-moment estimate.

### The proposed limiting laws

<a id="result-6"></a>

**Proposed Corollary 6.** Along every sequence of nonsingular curves over finite fields of characteristic greater than three with $`q\to\infty`$, the individual allowed measures at the $`X`$ scale converge weakly to

```math
d\mu_{\mathrm{sc}}(x)=\frac1{2\pi}\sqrt{4-x^2}\,
\mathbf1_{[-2,2]}(x)\,dx.
\qquad\text{(28)}
```

The same holds at exact individual unit variance. No averaging over curves, twists, or primes is required. Rational two-torsion order may vary along the sequence.

**Proof.** Equations (23)--(24) give all the moments of (28), and (22) gives a common compact support at the $`X`$ scale. Polynomial approximation proves weak convergence. The unit-variance scale differs by a factor tending uniformly to one.

For the full spectrum at scale $`\sqrt q`$, the empirical measure satisfies an exact decomposition into the forced zeros and the allowed measure. If $`d`$ is fixed, its limit is

```math
\left(1-\frac1d\right)\delta_0
+\frac1d\,(x\mapsto\sqrt d\,x)_*\mu_{\mathrm{sc}}.
\qquad\text{(29)}
```

Its even moments tend to $`d^{r-1}C_r`$. In particular the full-spectrum fourth, sixth, and eighth limits are $`(2,5,14)`$ for $`d=1`$, $`(4,20,112)`$ for $`d=2`$, and $`(8,80,896)`$ for $`d=4`$. The forced atom is part of the conclusion, rather than an exception to ignore.

## Chebyshev estimates

There is a useful refinement with polynomial rather than exponential growth in the degree of the test polynomial. Let $`U_j`$ denote the Chebyshev polynomial of the second kind, normalized by $`U_0=1`$, $`U_1(x)=2x`$.

For positive even $`j`$, the object corresponding to $`1\otimes\mathop{\mathrm{Sym}}\nolimits^jW`$ has rank

```math
R_j=\frac{j(j+1)(j+2)}{12}.
```

For odd $`j`$, the object corresponding to $`\rho\otimes\mathop{\mathrm{Sym}}\nolimits^jW`$ has rank

```math
R'_j=\frac{j(j+1)(j+2)}6.
```

These follow from Clebsch--Gordan and (17). For the even sequence, $`R_0=0`$, $`R_2=2`$, and

```math
R_{j+2}=2R_j-R_{j-2}+2(j+1).
```

For the odd sequence, $`R'_1=1`$, $`R'_3=10`$, with the corresponding increment $`4(j+1)`$. The character recurrences identify the Fourier traces on the allowed set with $`U_j(X_E/2)`$ in the even case, and $`\sqrt d\,U_j(X_E/2)`$ in the odd case. In the latter case the Fourier trace is zero off the allowed set.

There are no punctual constituents for positive $`j`$. Thus

```math
\left|\mathbb E U_j(X_E/2)\right|
\le\frac{d\,j(j+1)(j+2)}{12\sqrt q}
\quad(j=2,4,6,\ldots),
\qquad\text{(30)}
```

```math
\left|\mathbb E U_j(X_E/2)\right|
\le\frac{\sqrt d\,j(j+1)(j+2)}{6\sqrt q}
\quad(j=1,3,5,\ldots).
\qquad\text{(31)}
```

The [1 December supplement](../2026-12-01-ordinate-laws/ORDINATE_LAWS.md#result-1) derives an explicit discrepancy estimate from these Chebyshev bounds; the derivation inherits their geometric hypotheses.

## Arithmetic certificates in every even degree

The finite checker recorded parity and congruence patterns through degree twelve. The following argument proves those patterns in every even degree. It uses the signed quotient matrix from the preceding sections and introduces no additional geometric or asymptotic hypothesis. These elementary deductions are included to make the experimental checks auditable; no claim of historical novelty is intended.

<a id="result-7"></a>

**Proposed Proposition 7 (all-degree moment congruences).** Retain $`m=N/d`$, $`K_{A,B}=f(r_A-r_B)`$ and $`H=KK^{\mathsf T}`$. Set $`c=m-1`$. For every integer $`r\ge1`$, the integer

```math
Q_r=\frac{M_{2r}(E)}{d^{2r-1}}
    =\frac1m\mathop{\mathrm{tr}}\nolimits(H^r)
    =(H^r)_{A,A}
```

is independent of the chosen coset $`A`$, and satisfies

```math
Q_r\equiv c\pmod2.
```

If $`m`$ is even, then

```math
Q_r\equiv c^r\pmod4.
```

If additionally $`\varepsilon=-1`$, the stronger congruence holds:

```math
Q_r\equiv c^r\pmod8.
```

The characteristic polynomial of $`K`$ has the following coefficientwise reduction in $`\mathbf F_2[z]`$:

```math
\det(zI-K)\equiv
\begin{cases}
 (z+1)^m,&m\text{ even},\\[0pt]
 z(z+1)^{m-1},&m\text{ odd}.
\end{cases}
```

In particular the even-size determinant is odd. At odd size the algebraic multiplicity of a zero eigenvalue is at most one, in agreement with the earlier exact Fourier zero-count theorem.

**Proof.** The signed translations on $`G/D`$ commute with $`H`$ and act transitively on the coset coordinates. Conjugating by such a signed permutation leaves each diagonal entry of a matrix power unchanged up to permutation. Therefore all diagonal entries of $`H^r`$ are the same integer. Equation (13) identifies that integer with $`Q_r`$. This proves integrality and the asserted relation with the Fourier moment without division in a finite field.

Let $`J`$ be the $`m`$ by $`m`$ all-ones matrix. Since $`K`$ has zero diagonal and signs off the diagonal,

```math
K\equiv J-I\pmod2,\qquad J^2=mJ.
```

If $`m`$ is even, $`H\equiv I\pmod2`$. If $`m`$ is odd, $`H\equiv J+I\pmod2`$, and $`J+I`$ is idempotent with zero diagonal. Taking positive powers proves $`Q_r\equiv m-1\pmod2`$ in both cases.

Now let $`m`$ be even. The diagonal of $`H`$ equals $`c`$, and each off-diagonal entry is a sum of $`m-2`$ signs, hence is even. Write

```math
H=cI+2B,
```

where $`B`$ is a symmetric integer matrix with zero diagonal. The binomial expansion, valid because $`cI`$ commutes with $`B`$, gives

```math
(H^r)_{A,A}
=c^r+\sum_{j=2}^{r}\binom rj c^{r-j}2^j(B^j)_{A,A}.
```

The sum is empty when $`r=1`$. Every term in the sum is divisible by four, proving the congruence modulo four.

Suppose also $`\varepsilon=-1`$, so $`K`$ is skew-symmetric. Fix an index $`A`$ and conjugate $`K`$ by a diagonal sign matrix to make every off-diagonal entry in row $`A`$ equal to $`+1`$. This conjugation preserves skew-symmetry and every diagonal entry of every power of $`H`$ or $`B`$. In the switched matrix, for $`J_0\ne A`$,

```math
2B_{A,J_0}
=H_{A,J_0}
=\sum_{L\ne A,J_0}K_{J_0,L}.
```

Summing over $`J_0\ne A`$ gives zero, because the submatrix of $`K`$ obtained by deleting row and column $`A`$ is skew-symmetric. Consequently

```math
(B^2)_{A,A}
=\sum_{J_0\ne A}B_{A,J_0}^{\,2}
\equiv\sum_{J_0\ne A}B_{A,J_0}=0\pmod2.
```

In the binomial expansion, the term with $`j=2`$ is therefore divisible by eight; terms with $`j\ge3`$ already contain a factor eight. This proves the stronger congruence for every $`r`$.

Finally, the rank-one determinant identity for $`J`$ gives the polynomial identity

```math
\det\bigl((z+1)I-J\bigr)
=(z+1)^{m-1}(z+1-m)
```

over the integers. Reducing its coefficients modulo two proves the characteristic-polynomial formula. A zero eigenvalue of algebraic multiplicity at least two over characteristic zero would force divisibility by $`z^2`$ before and after reduction; the displayed odd-size polynomial has only one factor $`z`$. At even size, evaluation at $`z=0`$ gives an odd determinant.

All statements include $`m=1`$, when $`G=D`$, $`K=H=0`$ and every positive moment vanishes. At $`m=2`$, $`H=I`$, so the congruences hold with equality. For arbitrary symmetric or skew-symmetric sign matrices the same diagonal-power congruences remain valid; equality of all diagonal entries, and hence the integer formula involving $`\mathop{\mathrm{tr}}\nolimits(H^r)/m`$, uses the elliptic signed-translation symmetry.

These constraints are exact checks on finite arithmetic outputs. Satisfying them does not certify the complete value of a moment, the elliptic group implementation, or any limiting distribution.

## Finite verification and its limits

The new checkers reuse the previous note's finite-field arithmetic and elliptic group law. They are new checks of the identities, not an independent reimplementation of the underlying arithmetic. Exact integer calculations are distinguished from numerical spectral comparisons.

**Individual fourth moment.** The [individual fourth-moment checker](../../computational-checks/verify_individual_fourth.py) covers 1,670 models: all 942 nonsingular short models at primes 5 through 19, all 600 over $`\mathbf F_{25}`$, and 64 sampled models each over $`\mathbf F_{49}`$ and $`\mathbf F_{125}`$. Each selected model is also checked against its twist. The counts include isomorphic and repeated twist partners.

All recorded assertions passed: 73,546 weighted torsion/parameter checks, 7,826 weighted Gram identities, the exact individual and difference formulas, and the squared integer inequalities for the constants eight and six. Twelve numerical compressed-spectrum comparisons verify the individual mean, variance, and fourth-moment normalization. Three zero-function cases are included.

**Higher moments.** The [higher-moment checker](../../computational-checks/verify_higher_moments.py) covers 2,602 models in 1,301 twist pairs. The sample has 860 models with $`d=1`$, 1,284 with $`d=2`$, and 458 with $`d=4`$. It uses 24 prime fields from 5 to 1,009, together with $`\mathbf F_{25}`$, $`\mathbf F_{49}`$, $`\mathbf F_{125}`$, and targeted models over $`\mathbf F_{625}`$.

For the selected fields of size at most 127, the sampler includes every $`j`$-value other than 0 and 1728, with both quadratic-twist classes. Larger prime fields use a deterministic sample of 48 distinct $`j`$-values excluding 0 and 1728. All exceptional $`j=0,1728`$ classes are represented modulo the chosen quadratic twisting. This distinction concerns extra automorphisms, not ordinary versus supersingular reduction. Over $`\mathbf F_{625}`$, the five specified coefficient pairs $`(0,1)`$, $`(1,0)`$, $`(1,1)`$, $`(2,1)`$, and $`(3,0)`$ and their twists supply targeted checks; these are not an exhaustive sample. The dataset contains 1,158 models with $`\varepsilon=-1`$, and records the three zero-variance cases without assigning them a unit-variance normalization.

The recorded exact degrees are $`1,2,3,4,5,6,7,8,10,12`$. The computation enumerates the elliptic group in invariant-factor coordinates and evaluates integer cyclic convolutions. Every integer convolution has a checked intermediate-overflow bound before evaluation; final dot products use Python arbitrary-precision integers. No floating Fourier transforms or numerical eigenvalues are used for these raw higher moments. Normalized summaries in the JSON and CSV are floating-point evaluations of those exact integers.

All assertions passed, including 656 separate dense-matrix comparisons and 7,806 exact integer convolutions. The largest intermediate bound was 9,929,170,944,000, below the signed 64-bit limit, while final raw moments reached 78 bits. The records include the sixth/eighth centered-residual identities, all-even divisibility through degree twelve, and additional congruence checks.

**All-degree arithmetic certificates.** Proposition 7 gives a written proof for every positive degree parameter. The [dedicated checker](../../computational-checks/verify_all_degree_congruences.py) tests powers 1 through 20, corresponding to moment degrees 2 through 40, on 2,326 symmetric or skew-symmetric sign matrices and 352 elliptic models. It verifies 2,678 characteristic polynomials and 7,040 comparisons between full and compressed elliptic moments, with both character signs, all three rational two-torsion orders, and the zero-function cases. Every matrix calculation uses Python arbitrary-precision integers. The [recorded result](all_degree_congruences_results.json) separates these finite checks from the all-degree proof.

Finite-field convergence is not uniformly close in the tested small examples. At $`q=1009`$, the sampled individual unit-variance sixth moments range approximately from 4.169 to 6.205, and the eighth moments from 10.434 to 19.880. Their limits are five and fourteen, but the conservative theorem bounds allow substantial error at this field size. For the supersingular model $`y^2=x^3+1`$ over $`\mathbf F_{25}`$, the earlier paired $`s`$-scale sixth/eighth moments are about 12.355 and 52.307; over $`\mathbf F_{625}`$ they become about 5.006 and 14.299. Other exceptional models still have sizable finite errors. These observations are retained in the data.

Odd moments provide a useful sign check. Over $`\mathbf F_{13}`$, the model $`y^2=x^3+1`$ and its chosen twist have raw third moments 32 and 96. Thus twisting does not generally cancel odd moments when $`\varepsilon=1`$. The exact vanishing for $`\varepsilon=-1`$ was checked in all 1,158 such models.

![Individual sixth and eighth moments at exact unit variance. The full observed ranges are shown on logarithmic axes; colors distinguish rational two-torsion order and diamonds mark the targeted models over the field of size 625. The three zero-variance cases are omitted from this normalization.](individual_higher_moments.png)

To reproduce the recorded runs from the repository root:

```bash
python computational-checks/verify_individual_fourth.py
python computational-checks/verify_higher_moments.py
python computational-checks/verify_all_degree_congruences.py
```

The new research directory contains the JSON records, the higher-moment CSV, and the captured run summaries. Each JSON includes the source revision and hashes of the checker and shared arithmetic code.

The exact tests verify finite identities, not the general Tannakian group argument, purity, or a limiting law. The proof of Theorem 5 rests on the explicit geometric and arithmetic steps above and the cited published inputs. Separate AI review adds error checking but is not independent human certification.

### What remains for further research

The two motivating mathematical questions now have concrete proposed answers: an individual fourth-moment theorem and an all-moment allowed-spectrum theorem. Remaining work includes independent specialist examination of the complete proof, a comprehensive priority search, sharper constants or cancellation estimates, and improvements to the quantitative discrepancy estimate in the 1 December supplement. The exact higher-moment residuals also invite formulas finer than the uniform asymptotic bounds.

The standalone weighted fourth-moment proof remains useful even if a future review changes a step in the more demanding convolution argument. It should be evaluated on its own stated inputs.

## References and provenance

1. **L. Desbiens, curator; ChatGPT, AI mathematical contributor.** *Twist-paired fourth moments and rational two-torsion*, 28 November 2026. Public repository note, reviewed at commit 4393387: <https://github.com/desbiensl/AI_Developed_Finite_Field_Mathematics/blob/4393387/research/2026-11-28-twist-torsion/TWIST_TORSION.md>.

2. **L. Desbiens, curator; ChatGPT, AI mathematical contributor.** Historical Article IV, *Quaternionic symmetry and semicircle laws for elliptic Fourier transforms*, and companion 06, *Technical evidence for the quaternionic elliptic Fourier model*, editions of 2 November 2026. Public AI-developed research artifacts. The original odd-order proposal is the starting point for the audited and extended argument here; these documents are not independent external validation.

3. **B. Collas, M. Dettweiler, S. Reiter, W. Sawin.** *Monodromy of elliptic curve convolution, seven-point sheaves of $`G_2`$-type, and motives of Beauville type.* Journal für die reine und angewandte Mathematik **784** (2022), 1--26. DOI: 10.1515/crelle-2021-0070. Numbering used here is from arXiv:1803.05883v2, Proposition 1.2.2 and Lemmas 1.2.4--1.2.6: <https://arxiv.org/pdf/1803.05883>.

4. **P. Deligne.** *La conjecture de Weil. II.* Publications Mathématiques de l'IHÉS **52** (1980), 137--252. DOI: 10.1007/BF02684780. Theorem 3.3.1 and Corollary 3.3.4, with duality for proper purity. Original scan: <https://publications.ias.edu/sites/default/files/Number40.pdf>.

5. **A. Forey, J. Fresán, E. Kowalski.** *Arithmetic Fourier transforms over finite fields: generic vanishing, convolution, and equidistribution.* arXiv:2109.11961v6, 8 September 2025; accepted for Astérisque. Theorem 3.33 and Appendix A clarify arithmetic semisimplicity, purity, weights, and trace conventions. No final published volume is asserted. <https://arxiv.org/abs/2109.11961>. Author text: <https://people.math.ethz.ch/~kowalski/convolution-equidistribution.pdf>.

6. **N. M. Katz.** *Elliptic convolution, $`G_2`$, and elliptic surfaces.* Astérisque **370** (2015), 197--205. DOI: 10.24033/ast.970. Sections 1--2 describe property P and character fiber functors. Its ready-made equidistribution statement has hypotheses that cannot be used to discard this example's finite arithmetic component. Author text: <https://web.math.princeton.edu/~nmk/laumon15.pdf>.

The note follows the repository's CC BY 4.0 terms for prose and MIT terms for Python programs. No institutional endorsement, independent specialist certification, or comprehensive originality claim is made.
