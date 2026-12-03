# Twist-paired fourth moments and rational two-torsion

*An exact general formula, spectral compression, and a uniform fourth-moment limit*

**Research supplement 09** · 28 November 2026

**Curator** Louis Desbiens\
**Mathematical development** OpenAI’s ChatGPT\
**Status** Proposed results awaiting independent specialist review\
**Source edition** [`8b4e0a9`](https://github.com/desbiensl/AI_Developed_Finite_Field_Mathematics/tree/8b4e0a9) · CC BY 4.0

## Abstract

For a nonsingular elliptic curve in characteristic greater than three, rational two-torsion determines both the support of the quadratic ordinate spectrum and a correction to its twist-paired fourth moment. Translation by two-torsion permutes a single family of auxiliary elliptic traces. A uniform estimate for the resulting correlations gives a paired fourth-moment limit of two on the allowed characters. A signed quotient matrix gives the exact nonzero spectrum and leaves at most one additional zero among those characters.

**Keywords** elliptic curves, rational two-torsion, quadratic twists, fourth moments, spectral compression.

## Fourth moments and Fourier support

The 27 November supplement proved an exact fourth-moment identity for a quadratic-twist pair with odd group order and an autocorrelation formula allowing rational two-torsion. The same trace family governs the fourth moment for all rational two-torsion orders.

1. **A unified exact fourth moment.** Rational two-torsion contributes an explicit correlation correction. It can be computed from one array of auxiliary elliptic traces.
2. **A uniform estimate for that correction.** Local monodromy, the Grothendieck trace formula, and Deligne's weight theorem give an explicit bound. After restricting to the allowed characters and using the correct variance scale, the paired fourth moment tends uniformly to two.
3. **Exact spectral compression and zero counts.** An $`N`$ by $`N`$ convolution matrix reduces to a signed matrix of size $`N/d`$, where $`d`$ is the rational two-torsion order. Reduction modulo two shows that there is at most one additional zero within the allowed character set.
4. **Arithmetic refinements.** Correlations and fourth moments satisfy exact divisibility and congruence constraints, including zero autocorrelation at rational order-four shifts when $`\chi(-1)=-1`$.

The fourth-moment limit is a single-moment result. It does not establish higher Catalan moments, a limiting semicircle distribution, or the full convolution-group claims in the historical manuscripts.

## Setting and the elementary input

Let $`k=\mathbf F_q`$ have characteristic greater than three, and let

```math
E:y^2=g(x)=x^3+ax+b,\qquad
\Delta_0=-4a^3-27b^2\ne0.
```

Extend the quadratic character by $`\chi(0)=0`$. Put

```math
G=E(k),\quad N=|G|,\quad t=q+1-N,\quad
D=E[2](k),\quad d=|D|\in\{1,2,4\},
```

```math
\varepsilon=\chi(-1),\qquad m=N/d,\qquad s=q+1-d.
```

The letter $`m`$ denotes the group quotient size; $`s`$ denotes the number of nonsingular field parameters. They are generally different. Let $`R`$ be the set of rational roots of $`g`$, and let

```math
U=\{u\in k:g(u)\ne0\},\qquad |R|=d-1,\qquad |U|=s.
```

For every $`u\in U`$, define

```math
H_u:w^2=(x-u)g(x),\qquad A(u)=q+1-\#H_u(k).
```

For $`e\in R`$, also put

```math
K_{e,u}:z^2=(x-u)\frac{g(x)}{x-e},
\qquad B_e(u)=\chi(u-e)a(K_{e,u}).
```

All these curves are smooth genus-one curves with a rational point. Point counting on the monic quartic gives

```math
A(u)=-1-\sum_{x\in k}\chi(g(x))\chi(x-u).
```

The $`-1`$ accounts for its two rational points at infinity.

Define the ordinate character, its autocorrelation, and its Fourier coefficients by

```math
f(O)=0,\quad f(P)=\chi(y(P)),\quad
C_E(T)=\sum_{P\in G}f(P)f(P+T),
```

```math
S_E(\psi)=\sum_{P\in G}f(P)\psi(P),\qquad
M_4(E)=\frac1N\sum_{\psi\in\widehat G}|S_E(\psi)|^4.
```

No cyclicity or prime-order assumption is imposed.

### The all-group autocorrelation identity

For $`S=(e,0)\in D`$ define $`\kappa(S)=\chi(-g'(e))`$, and set $`\kappa(O)=1`$. The previous supplement [1, Theorem 6] gives

```math
f(P+S)=\kappa(S)f(P),\qquad
C_E(S)=\kappa(S)(N-d),
```

and, for $`T=(u,v)\notin D`$,

```math
C_E(T)=-\varepsilon\left[A(u)+\sum_{e\in R}B_e(u)\right].
\qquad\text{(1)}
```

Here $`\kappa`$ is a character of $`D`$. If $`f`$ is not identically zero, its character property follows by composing translations. If $`G=D`$, it still holds: for $`d=4`$ the product of its three nonidentity values is the quadratic character of the square discriminant of the split cubic.

For completeness, the elementary mechanism behind (1) is as follows. The characters of $`G/2G`$ are the trivial character and the two-descent characters $`\eta_e`$ for $`e\in R`$.

Define $`\eta_e(O)=1`$, $`\eta_e(e,0)=\chi(g'(e))`$, and
$`\eta_e(P)=\chi(x(P)-e)`$ at every other point.

The chord identity with $`Q=T-P`$ turns the convolution sum into a sum over $`2P-T`$. This map is $`d`$ to one onto the coset $`-T+2G`$. Character orthogonality projects onto that coset. The trivial character gives $`-a(H_u)`$; the character $`\eta_e`$ gives $`-a(K_{e,u})`$, multiplied by $`\eta_e(T)=\chi(u-e)`$. The exceptional descent value at $`(e,0)`$ restores the omitted cubic summand exactly. Finally $`f*f=\varepsilon C_E`$. Every midpoint contributes one, and inputs in $`D`$ or $`T-D`$ contribute zero. This also explains why dropping the odd-order hypothesis without adding the extra terms is invalid.

Finite Parseval gives the exact identity

```math
M_4(E)=\sum_{T\in G}C_E(T)^2.
\qquad\text{(2)}
```

## A torsion action on a single trace family

For $`S=(e,0)\in D`$, define

```math
\tau_S(u)=e+\frac{g'(e)}{u-e},\qquad \tau_O(u)=u.
```

These are the $`x`$-coordinate transformations induced by translation by rational two-torsion. They act on $`U`$ and satisfy $`\tau_S\tau_T=\tau_{S+T}`$.

<a id="result-1"></a>

**Proposed Lemma 1.** Put $`B_O=A`$, and write $`B_S=B_e`$ for $`S=(e,0)`$. Then

```math
\boxed{B_S(u)=\kappa(S)A(\tau_S(u)).}
\qquad\text{(3)}
```

**Proof.** Write $`c=g'(e)\ne0`$, $`x'=\tau_S(x)`$, and $`u'=\tau_S(u)`$. The translation formulas give

```math
g(x')=\frac{c^2g(x)}{(x-e)^4}
```

and hence

```math
(x'-u')g(x')
=-\frac{c^3}{u-e}\,
\frac{(x-u)\,g(x)/(x-e)}{(x-e)^4}.
```

The change of variables therefore identifies $`H_{\tau_S(u)}`$ with the quadratic twist of $`K_{e,u}`$ by $`-c^3/(u-e)`$. Its twisting character is $`\kappa(S)\chi(u-e)`$, proving (3). The same formula shows that $`\tau_S`$ permutes the nonsingular parameter set. These statements concern smooth completions, so the poles in the affine change of variables create no omitted fibers.

Define the exact arithmetic corrections

```math
Z_e(E)=\sum_{u\in U}A(u)B_e(u)
=\kappa(e,0)\sum_{u\in U}A(u)A(\tau_{(e,0)}(u)),
```

```math
\mathcal Z(E)=\sum_{e\in R}Z_e(E).
\qquad\text{(4)}
```

Thus only one array $`A(u)`$ is needed to compute every correction. There is no correction when $`d=1`$, one when $`d=2`$, and three when $`d=4`$.

### The exact diagonal norm

<a id="result-2"></a>

**Proposed Lemma 2.** With $`V=(q+1)s-t^2`$,

```math
\sum_{u\in U}A(u)^2=V,\qquad
\sum_{u\in U}B_S(u)^2=V\quad(S\in D).
\qquad\text{(5)}
```

**Proof.** Extend the character-sum expression for $`A`$ to all $`u\in k`$, denoting this extension by $`\widetilde A`$. At roots it is a numerical sum, not the trace of a smooth quartic. Quadratic-character orthogonality gives

```math
\sum_{u\in k}\widetilde A(u)^2
=q+q\sum_x\chi(g(x))^2
-\left(\sum_x\chi(g(x))\right)^2
=q+q(q-d+1)-t^2.
```

At a rational root $`e`$, the monic squarefree quadratic $`g(x)/(x-e)`$ has character sum $`-1`$. Removing its value at $`e`$ gives

```math
\widetilde A(e)=\chi(g'(e)).
```

Subtracting these $`d-1`$ squares yields (5). The remaining equalities follow from (3), because each $`\tau_S`$ is a permutation and $`\kappa(S)^2=1`$.

### Gram relations and a projection

With the ordinary counting inner product on functions on $`U`$, the group action gives

```math
\langle B_S,B_T\rangle
=\langle A,B_{S+T}\rangle.
```

There are $`d`$ ordered pairs $`(S,T)`$ with a specified sum. Consequently

```math
\left\|\sum_{S\in D}B_S\right\|_2^2
=d\bigl(V+\mathcal Z(E)\bigr).
\qquad\text{(6)}
```

For full rational two-torsion, the six unordered mixed terms collapse into two copies of the three $`Z_e`$ values. They need not be equal individually.

Equivalently, the operator

```math
(\Pi_\kappa A)(u)=\frac1d\sum_{S\in D}\kappa(S)A(\tau_S(u))
```

is the orthogonal projection onto the $`\kappa`$ character space of this permutation action, and

```math
d^2\|\Pi_\kappa A\|_2^2=d(V+\mathcal Z(E)).
\qquad\text{(7)}
```

In particular $`-V\le\mathcal Z(E)\le(d-1)V`$ without using any asymptotic theorem.

## The unified exact twist-pair fourth moment

Let $`\delta\in k^\times`$ be a nonsquare and set

```math
E^{(\delta)}:y^2=x^3+\delta^2ax+\delta^3b.
```

It has order $`N_\delta=q+1+t`$ and the same rational two-torsion order $`d`$.

<a id="result-3"></a>

**Proposed Theorem 3.** For every nonsingular $`E/k`$ in the stated characteristic,

```math
\boxed{
M_4(E)+M_4(E^{(\delta)})
=2d\,s(2s+d)+2d\,\mathcal Z(E),
\qquad s=q+1-d.
}
\qquad\text{(8)}
```

The correction $`\mathcal Z`$ is invariant under quadratic twisting. An equivalent expression is

```math
\boxed{
M_4(E)+M_4(E^{(\delta)})
=2d(s^2+t^2)+2d^2\|\Pi_\kappa A\|_2^2.
}
\qquad\text{(9)}
```

**Proof.** Under $`u\mapsto\delta u`$, the auxiliary quartic is unchanged up to the isomorphism $`x'=\delta x`$, $`w'=\delta^2w`$. Each cubic $`K_{e,u}`$ becomes its nonsquare quadratic twist, while its multiplier $`\chi(u-e)`$ also changes sign. Thus every $`B_S`$ is unchanged after transport of the parameters and torsion labels.

Above $`u`$ and $`\delta u`$, the original curve and its twist have multiplicities $`1+\chi(g(u))`$ and $`1-\chi(g(u))`$. On $`U`$ their sum is two. All $`d`$ shifts in $`D`$ have squared correlation $`(N-d)^2`$. Using (1) and (2),

```math
M_4(E)+M_4(E^{(\delta)})
=d\bigl[(s-t)^2+(s+t)^2\bigr]
+2\left\|\sum_{S\in D}B_S\right\|_2^2.
```

Equations (5)--(7) turn this into

```math
2d(s^2+t^2)+2d\bigl((q+1)s-t^2+\mathcal Z(E)\bigr),
```

which is (8), since $`q+1=s+d`$. The formula remains valid when one group equals its two-torsion subgroup and its ordinate predicate is zero.

**Odd-order case.** If $`d=1`$, then $`s=q`$ and $`\mathcal Z=0`$, so

```math
M_4(E)+M_4(E^{(\delta)})=4q^2+2q.
```

This recovers the previous theorem with its odd-order hypothesis explicit.

### Why the correction cannot be discarded

Over $`\mathbf F_{11}`$, choose the nonsquare $`\delta=2`$. Both curves below have $`N=12`$, $`t=0`$, $`d=2`$, cyclic rational group, and nontrivial torsion character $`\kappa(S)=-1`$.

| Curve | Twist | $`M_4(E)`$ | $`M_4(E^{(2)})`$ | Pair | $`\mathcal Z`$ |
|:--|:--|--:|--:|--:|--:|
| $`y^2=x^3+1`$ | $`y^2=x^3+8`$ | 264 | 520 | 784 | $`-24`$ |
| $`y^2=x^3+x`$ | $`y^2=x^3+4x`$ | 520 | 520 | 1040 | 40 |

The common polynomial part of (8) is $`880`$, and the correction is $`4\mathcal Z`$. Therefore $`q`$, the trace, the rational group, and the torsion signs do not determine the paired fourth moment.

For a full-torsion example, $`E/\mathbf F_{11}:y^2=x^3+x+2`$ has roots $`(5,7,10)`$ with corresponding corrections $`(32,-48,0)`$. Their sum is $`-16`$, giving paired fourth moment $`1152`$.

## Bounding the correction and proving a fourth-moment limit

This section uses standard results on étale cohomology: the Grothendieck trace formula, the tame Euler-characteristic formula, and Deligne's theorem on weights [4,5]. It is logically separate from the elementary finite identities above.

<a id="result-4"></a>

**Proposed Theorem 4.** For each rational root $`e`$,

```math
\boxed{|Z_e(E)|\le8q^{3/2}.}
\qquad\text{(10)}
```

Consequently

```math
|\mathcal Z(E)|\le8(d-1)q^{3/2}.
\qquad\text{(11)}
```

The constants are uniform in the nonsingular curve and the finite field of characteristic greater than three.

**Proof.** Let $`\mathscr U`$ be the open curve over $`k`$ obtained from $`\mathbf P^1_k`$ by removing the zero divisor of $`g`$ and infinity. After base change to $`\bar k`$ it has four punctures, even when some roots are not rational. Its $`k`$-rational points are precisely $`U`$.

Choose $`\ell`$ different from the characteristic and from two. The smooth proper family $`H_u`$ supplies a rank-two lisse sheaf $`\mathcal V=R^1\pi_*\mathbf Q_\ell`$ on $`\mathscr U`$, pure of weight one, with trace $`A(u)`$. The tensor product

```math
\mathcal W_e=\mathcal V\otimes\tau_e^*\mathcal V
```

has rank four, is pure of weight two, and has trace $`A(u)A(\tau_e(u))`$.

We need its local behavior and its compactly supported cohomology, rather than a classification of its full monodromy group.

At a finite root $`e`$ of $`g`$, use the cubic model

```math
Y^2=X^3+g'(u)X^2+3u g(u)X+g(u)^2.
```

Its invariants are

```math
\Delta=16g(u)^2\Delta_0,\qquad
c_4=16\bigl(g'(u)^2-9u g(u)\bigr).
```

Since $`g'(e)\ne0`$, the discriminant has valuation two and $`c_4`$ is a unit. The fiber has multiplicative type $`I_2`$, with tame unipotent inertia.

At infinity write $`v=1/u`$. The quadratic twist by $`-v`$ has the equation

```math
Y^2=(1-vx)g(x).
```

Its homogeneous quartic is $`(Z-vX)(X^3+aXZ^2+bZ^3)`$, squarefree at $`v=0`$. Thus the twisted family has good reduction there. The original family's geometric inertia acts by the nontrivial quadratic scalar, namely $`-I`$.

The involution $`\tau_e`$ permutes the same four punctures and sends infinity to $`e`$. Therefore, at infinity, the two factors of $`\mathcal W_e`$ have inertia $`-I`$ and a unipotent matrix. A suitable tame inertia element acts on their tensor product with every eigenvalue equal to $`-1`$. Its difference from the identity is invertible. Hence the local coinvariants, and thus the global geometric coinvariants, vanish. This gives

```math
H_c^2(\mathscr U_{\bar k},\mathcal W_e)=0.
```

Also $`H_c^0=0`$ because $`\mathscr U`$ is connected and nonproper and the sheaf is lisse. The sheaves are tame at all four punctures. The Euler-characteristic formula therefore gives

```math
\chi_c(\mathscr U_{\bar k},\mathcal W_e)
=4(2-4)=-8,
\qquad \dim H_c^1=8.
```

By the trace formula,

```math
\sum_{u\in U}A(u)A(\tau_e(u))
=-\mathop{\mathrm{Tr}}\nolimits\bigl(\mathop{\mathrm{Frob}}\nolimits_q\mid H_c^1\bigr).
```

Deligne's weight theorem bounds each of its eight Frobenius eigenvalues by $`q^{3/2}`$ in complex absolute value. Multiplication by $`\kappa(e,0)`$ does not change the bound. This proves (10), and summing proves (11).

The vanishing of $`H_c^2`$ is justified by coinvariants, not by an unstated global semisimplicity assumption. No individual or product monodromy classification is needed for this estimate.

## Exact spectral compression and zero counts

The torsion translation identity implies that the Fourier transform is supported on

```math
\mathcal A_\kappa
=\{\psi\in\widehat G:\psi(S)=\kappa(S)\text{ for every }S\in D\}.
```

Call this the allowed character set. It has size $`m=N/d`$ and may contain one further zero, characterized below.

<a id="result-5"></a>

**Proposed Theorem 5.** Choose one representative $`r_A`$ of each coset $`A\in G/D`$ and form

```math
K_{A,B}=f(r_A-r_B).
```

Then $`K`$ is an $`m`$ by $`m`$ integer matrix with zero diagonal and all off-diagonal entries equal to $`1`$ or $`-1`$. It satisfies $`K^{\mathsf T}=\varepsilon K`$. The full convolution matrix $`L_{P,Q}=f(P-Q)`$ is unitarily equivalent to

```math
\boxed{dK\ \oplus\ 0_{N-m}.}
\qquad\text{(12)}
```

Its eigenvalues are the Fourier coefficients $`S_E(\psi)`$, using eigenvectors $`P\mapsto\psi(-P)`$. The allowed coefficients are exactly the eigenvalues of $`dK`$, including multiplicity.

**Proof.** On each coset use the unit vector $`u_A(r_A+S)=\kappa(S)/\sqrt d`$, zero elsewhere. The translation identity shows that $`L`$ acts on their span by $`dK`$. A vector orthogonal to this span has zero $`\kappa`$-weighted sum on every coset and is annihilated by $`L`$. The diagonal and sign properties follow from the zero set of $`f`$ being exactly $`D`$, and the transpose relation follows from $`f(-P)=\varepsilon f(P)`$.

Changing representatives conjugates $`K`$ by a diagonal sign matrix. Its spectrum is therefore independent of the choices. This construction requires no explicit enumeration of group characters.

### There is at most one additional zero

<a id="result-6"></a>

**Proposed Theorem 6.** If $`m`$ is even, exactly $`N-m`$ Fourier coefficients vanish. If $`m`$ is odd, at most one further coefficient vanishes. The only possible additional zero is at the unique real character extending $`\kappa`$,

```math
\psi_0(P)=\kappa([m]P).
\qquad\text{(13)}
```

Thus, for odd $`m`$, the exact zero count is $`N-m`$ plus one if $`S_E(\psi_0)=0`$, and $`N-m`$ otherwise.

If $`\varepsilon=-1`$, the full answer is

```math
\boxed{
\#\{\psi:S_E(\psi)=0\}
=N-m+\mathbf 1_{m\text{ odd}}.
}
\qquad\text{(14)}
```

If $`\varepsilon=1`$, an additional zero is possible only when $`m\equiv1\pmod4`$.

**Proof.** Modulo two, $`K=J-I`$, where every entry of $`J`$ is one. For even $`m`$ this matrix is invertible; for odd $`m`$ it has rank $`m-1`$. A nonzero minor modulo two is a nonzero integer minor, so these are lower bounds for the rank over the rationals. This proves the nullity assertions.

For odd $`m`$, multiplication by $`m`$ sends $`G`$ into $`D`$ and acts as the identity on $`D`$, establishing (13). Uniqueness follows because the odd-order quotient $`G/D`$ has no nontrivial real character. Since $`f`$ is real, zero coefficients occur in inverse-character pairs. A singleton zero must therefore be at $`\psi_0`$. When $`\varepsilon=-1`$, $`K`$ is skew-symmetric of odd size and is singular, forcing that zero.

When $`\varepsilon=1`$ and $`m`$ is odd, the function $`h(P+D)=f(P)\psi_0(P)`$ is a well-defined even sign function on $`G/D`$, with $`h(0)=0`$. Pairing each nonzero coset with its negative gives

```math
S_E(\psi_0)/d=\sum_A h(A)\equiv m-1\pmod4.
```

For $`m\equiv3\pmod4`$ this coefficient cannot vanish. All assertions include $`G=D`$, when $`m=1`$ and $`f`$ is identically zero.

### Exact correlation and moment refinements

The Gram matrix of $`K`$ gives

```math
\boxed{(KK^{\mathsf T})_{A,B}=C_E(r_B-r_A)/d.}
\qquad\text{(15)}
```

All correlations are therefore divisible by $`d`$. At a shift outside $`D`$, exactly $`m-2`$ reduced products are nonzero signs, so

```math
C_E(T)/d\equiv m\pmod2.
```

If $`\varepsilon=-1`$ and $`T`$ has order four, then $`C_E(T)=0`$. Indeed $`\kappa(2T)=\varepsilon=-1`$, while $`-T=T+2T`$ and autocorrelation is even.

Let $`\mathcal R`$ be coset representatives containing $`O`$. Then

```math
\boxed{
M_4(E)=d^3Q_E,\qquad
Q_E=\sum_{T\in\mathcal R}\left(C_E(T)/d\right)^2
=\frac1m\mathop{\mathrm{tr}}\nolimits\bigl((KK^{\mathsf T})^2\bigr)\in\mathbf Z.
}
\qquad\text{(16)}
```

In particular $`d^3`$ divides $`M_4(E)`$. If $`m`$ is odd, $`Q_E\equiv m(m-1)\pmod8`$, because its $`m-1`$ off-origin terms are odd squares. If $`m`$ is even, $`Q_E\equiv1\pmod4`$. When additionally $`\varepsilon=-1`$, the stronger congruence is $`Q_E\equiv1\pmod8`$: non-self-inverse quotient shifts pair, and the remaining nonzero self-inverse shifts lift to order-four points and have zero correlation.

## The correctly normalized fourth-moment limit

Give each curve's entire allowed character set equal weight, including the possible additional zero.
Set $`\gamma_\varepsilon=1`$ when $`\varepsilon=1`$, and
$`\gamma_\varepsilon=-i`$ when $`\varepsilon=-1`$. Define

```math
Y_E(\psi)=\frac{\gamma_\varepsilon S_E(\psi)}{\sqrt{ds}}.
```

These variables are real. Give the allowed spectrum of $`E`$ and that of its quadratic twist mass one-half each. The common denominator remains valid even if $`G=D`$ for one curve.

<a id="result-7"></a>

**Proposed Corollary 7.** This equal mixture has mean zero and

```math
\boxed{
\mathbb E Y^2=1,\qquad
\mathbb E Y^4=2+\frac d{s}+\frac{\mathcal Z(E)}{s^2}.
}
\qquad\text{(17)}
```

In particular

```math
\boxed{
\left|\mathbb E Y^4-2\right|
\le\frac d{s}
+\frac{8(d-1)q^{3/2}}{s^2}.
}
\qquad\text{(18)}
```

Therefore the paired allowed-spectrum fourth moment tends to two uniformly as $`q`$ tends to infinity, over all nonsingular curves in characteristic greater than three, allowing $`d`$ to vary.

**Proof.** Summing over allowed characters annihilates every point outside $`D`$, while $`f`$ is zero on $`D`$, so the mean is zero. Parseval and support give second moment $`(N-d)/s`$ for each allowed spectrum. Their equal average is one because $`N+N_\delta=2(q+1)`$. The fourth moment of a single allowed spectrum is $`M_4(E)/(ds^2)`$. Adding with equal weights and using (8) proves (17); Theorem 4 proves (18).

For $`d=1`$, this is the earlier exact value $`2+1/q`$. For $`d=2`$ or $`4`$, the finite correction is necessary even after removing forced zeros. The two $`\mathbf F_{11}`$ examples have fourth moments $`49/25`$ and $`13/5`$ at this unit-variance scale. Their allowed sets each contain six nonzero coefficients, so this difference is not a zero-count or normalization artifact.

The full spectra retain a zero atom of mass at least $`1-1/d`$. For any fixed $`d\gt 1`$, they cannot converge to the continuous semicircle law. The limit just established concerns the fourth moment of the allowed spectra. Proving a full limiting distribution requires additional moments or an appropriate equidistribution argument.

### A finite projection-rank check

The fixed points of $`\tau_e`$ satisfy $`(u-e)^2=g'(e)`$, giving $`1+\chi(g'(e))`$ points in $`U`$. Taking the trace of $`\Pi_\kappa`$ yields

```math
\mathop{\mathrm{rank}}\nolimits\,\Pi_\kappa
=\frac{s+\varepsilon(d-1)+\sum_{e\in R}\kappa(e,0)}d.
\qquad\text{(19)}
```

For example, over $`\mathbf F_7`$ with $`d=4`$ and nontrivial $`\kappa`$, this rank is zero. The curve $`y^2=x^3+3x`$ has $`N=8`$, and every non-two-torsion correlation vanishes. Its fourth moment and that of its twist are both $`64`$, giving paired value $`128`$.

## Relation to published research

**Quartic-to-cubic conversion.** Nica's 2026 paper [2, Theorem 2.2] supplies a general character-sum transformation. For $`(x-u)g(x)`$ it yields

```math
G_u(Z)=Z^3+aZ^2+(au^2+3bu)Z+(b+au)^2-bu^3.
```

The translation $`Z=X+u^2`$ gives

```math
G_u(X+u^2)
=X^3+g'(u)X^2+3u g(u)X+g(u)^2,
```

exactly the cubic used above. This conversion belongs to established background; the new claims in this note concern its use in elliptic-group autocorrelation, paired moments, and torsion spectral compression. Nica also identifies the older geometric transformation behind his formula.

**Torsion obstructions to correlation.** Mérai [3, Example 3.1] gives a large-correlation example caused by rational two-torsion, using the abscissa character on $`y^2=x^3-2x`$ over $`\mathbf F_{19}`$. The general phenomenon therefore predates this project. Our ordinate translation identity and its exact matrix and moment consequences are more specific statements. A targeted literature search did not establish their historical priority.

**Weights and local geometry.** Theorem 4 applies Deligne's standard weight theorem [4] with the trace and Euler-characteristic formulas described in [5]. The explicit local checks are supplied here. This argument proves the stated fourth-moment estimate without proving the historical manuscripts' larger convolution-group claims.

## Reproducibility and results

The new program is **computational-checks/verify_twist_torsion.py**. It implements finite fields and the elliptic group law independently of the earlier checker's arithmetic helpers. Polynomial-basis encodings allow extension fields as well as prime fields.

Run from the repository root:

~~~sh
python computational-checks/verify_twist_torsion.py
~~~

Assertions must remain enabled. NumPy performs exact integer matrix products and separate numerical eigenvalue checks. The default output and run log are in this note's directory.

| Scope | Models |
|:--|--:|
| Every nonsingular short model, primes $`5`$ through $`43`$ | 7,968 |
| Every nonsingular short model over $`\mathbf F_{25}`$ | 600 |
| Every nonsingular short model over $`\mathbf F_{49}`$ | 2,352 |
| Deterministic sampled models over $`\mathbf F_{125}`$, closed under the chosen twist | 128 |
| Total | 11,048 |

The fields use the irreducible polynomials $`z^2+2`$ over $`\mathbf F_5`$, $`z^2+1`$ over $`\mathbf F_7`$, and $`z^3+z+1`$ over $`\mathbf F_5`$. The program verifies inverses for every nonzero field element.

All 11,048 recorded models passed. They comprise 3,796 models with $`d=1`$, 5,516 with $`d=2`$, and 1,736 with $`d=4`$. Three cases with $`G=D`$ are included. Exact checks cover:

- 408,476 quartic/cubic trace comparisons;
- 388,640 torsion trace transformations;
- 53,636 Gram-pair identities;
- 408,476 non-two-torsion correlations;
- the full matrix factorization, rank modulo two, canonical exceptional character, and moment divisibility on every model;
- 3,480 order-four zero correlations;
- 11,048 model-by-model twist comparisons and the unified fourth-moment formula.

An additional 1,051 numerical full-spectrum calculations check the reduced eigenvalues, zero multiplicity, and fourth moments. Exact ranks are justified by the matrix argument, rather than by a numerical threshold. The JSON records the numerical discrepancy and software versions.

The models include isomorphic repetitions. The twist comparisons are not independent statistical samples. Finite computations check the identities and the numerical inequality in their stated range; they do not prove the cohomological weight theorem or substitute for the general argument of Theorem 4.

## References and provenance

1. **L. Desbiens, curator; ChatGPT, AI mathematical contributor.** *Finite-field mathematics: research revision and new exact identities*, 27 November 2026. Sections 3--6, especially Theorems 3 and 6. Public repository supplement: <https://github.com/desbiensl/AI_Developed_Finite_Field_Mathematics/blob/8b4e0a9/research/2026-11-review/RESEARCH_REVISION.md>.

2. **B. Nica.** *On quadratic character sums over quartics.* Finite Fields and Their Applications **110** (February 2026), 102755. DOI: 10.1016/j.ffa.2025.102755. Theorem 2.2. Primary text: <https://arxiv.org/html/2507.09991v1>.

3. **L. Mérai.** *Construction of pseudorandom binary sequences over elliptic curves using multiplicative characters.* Publicationes Mathematicae Debrecen **80** (2012), 199--213. Example 3.1. Journal page and full text: <https://publi.math.unideb.hu/paper/1655>.

4. **P. Deligne.** *La conjecture de Weil. II.* Publications Mathématiques de l'IHÉS **52** (1980), 137--252. Theorem 3.3.1 and Corollary 3.3.4 (pp. 204--206), weights under compactly supported direct image. DOI: 10.1007/BF02684780. <https://numdam.org/articles/10.1007/BF02684780/>.

5. **B. Grove and H. Saad.** *Hypergeometric distributions and joint families of elliptic curves.* Research in the Mathematical Sciences **12** (2025), 74. Section 3.1: Theorems 3.2--3.5 (trace, weights, and Euler characteristic), Lemma 3.4 (coinvariants), and Lemma 3.10 (multiplicative inertia). DOI: 10.1007/s40687-025-00554-2. <https://link.springer.com/article/10.1007/s40687-025-00554-2>.

This note continues the repository's human-directed, substantially AI-developed investigation. It records proposed proofs, the classical theorems they use, computational checks, and the remaining limits. It makes no claim of independent human certification, institutional affiliation, or comprehensive novelty review. Prose follows the repository's CC BY 4.0 license; Python programs follow its MIT license.
