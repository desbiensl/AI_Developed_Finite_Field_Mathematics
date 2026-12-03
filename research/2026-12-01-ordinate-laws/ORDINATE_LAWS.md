# Quadratic and cubic ordinate characters on elliptic curves

*Effective distribution, independent auxiliary traces, and an explicit cubic determinant*

**Research supplement 11** · 1 December 2026

**Curator** Louis Desbiens\
**Mathematical development** OpenAI’s ChatGPT\
**Status** Proposed results awaiting independent specialist review\
**Source edition** [`30d05e1`](https://github.com/desbiensl/AI_Developed_Finite_Field_Mathematics/tree/30d05e17c31213fa0318eabe0eda0f606bfcd3e7) · CC BY 4.0

## Abstract

For quadratic ordinate characters, the November Chebyshev estimates give an explicit discrepancy bound of $`5(d/q)^{1/8}`$ for the allowed spectrum. Auxiliary elliptic traces along fixed iterates of a separable odd-degree endomorphism of degree greater than one have product geometric monodromy. For cubic characters, a field sum determines the determinant and the rotation of a proposed $`SU(3)`$ trace law. A separate rank-three argument identifies the positive leading contribution of the triangle term in the quadratic sixth moment. Exact computations and Lean declarations verify specified finite identities and elementary steps.

**Keywords** ordinate characters, elliptic Fourier transform, discrepancy, monodromy, cubic determinant, sixth moment.

## Conventions

Let $`k=\mathbf F_q`$ with characteristic $`p\gt 3`$, and let $`E:y^2=g(x)=x^3+ax+b`$ be nonsingular. Put $`G=E(k)`$, $`N=|G|`$, $`t=q+1-N`$, $`D=E[2](k)`$, $`d=|D|\in\{1,2,4\}`$ and $`n=N-d`$. Write $`B=E[2](\bar k)\setminus\{O\}`$ for the **three geometric** finite branch points. A sum over $`D`$ uses rational points. For a group function $`u`$ put

```math
\widehat u(\psi)=\sum_{P\in G}u(P)\psi(P),\qquad
(u*v)(T)=\sum_{P\in G}u(P)v(T-P).
```

The quadratic character $`\chi`$ and the order-three character $`\xi`$, when it exists, take value zero at zero. Set $`f(O)=0`$, $`f(P)=\chi(y(P))`$ elsewhere, and $`\varepsilon=\chi(-1)`$. On $`D`$ put $`\kappa(O)=1`$ and $`\kappa((e,0))=\chi(-g'(e))`$. The November translation formula gives $`f(P+S)=\kappa(S)f(P)`$ and the character $`\kappa`$ on $`D`$. Write $`\mathscr A=\{\psi:\psi|_D=\kappa\}`$, and give each of its $`N/d`$ characters equal weight, including any zero coefficient. With $`\gamma=1`$ for $`\varepsilon=1`$ and $`\gamma=-i`$ otherwise, define

```math
X(\psi)=\gamma\widehat f(\psi)/\sqrt{dq},\qquad
v=\mathbb E_{\mathscr A}X^2=n/q,\qquad
M_{2r}=N^{-1}\sum_\psi |\widehat f(\psi)|^{2r}.
```

The radius-two semicircle law $`\sigma`$ has density $`(2\pi)^{-1}\sqrt{4-x^2}`$ on $`[-2,2]`$. Its angle parametrization $`x=2\cos\theta`$ has density $`2\sin^2\theta/\pi`$. Write $`U_j(\cos\theta)=\sin((j+1)\theta)/\sin\theta`$, with continuous endpoint values. Parameter averages in Section 2 are over rational points of a base curve. The quadratic and cubic Fourier laws are averages over group characters.

## 1. A finite discrepancy bound for each allowed spectrum

For probability measures on $`\mathbf R`$, let $`D_{\mathrm{K}}(\mu,\nu)=\sup_x|\mu(({-}\infty,x])-\nu(({-}\infty,x])|`$ and $`D_{\mathrm{int}}`$ be the supremum over closed intervals. Write $`\mu`$ for the law of $`X`$ on $`\mathscr A`$, and $`b_j=|\mathbb E_{\mathscr A}U_j(X/2)|`$.

<a id="result-1"></a>

**Proposed Theorem 1 (from the November Chebyshev estimates).** For each integer $`M\ge1`$,

```math
D_{\mathrm{K}}(\mu,\sigma)\le D_{\mathrm{int}}(\mu,\sigma)
\le \frac{4}{M+1}+4\sum_{j=1}^M
\left(\frac1{M+1}+\frac1{\pi j}\right)b_j.
```

In particular,

```math
D_{\mathrm{int}}(\mu,\sigma)\le \min\{1,\ 5(d/q)^{1/8}\}.
```

For a field-specific evaluation one may set $`b_1=0`$, $`b_2=|n/q-1|`$, and all odd $`b_j=0`$ when $`\varepsilon=-1`$.

**Proof.** The pointwise bound in the November 29 note puts $`X`$ in $`[-2,2]`$. Apply the two angle polynomials of David–Gafni–Malik–Prabhu–Turnage-Butterbaugh, Lemma 2.1 [1], to the inverse image of the interval under $`2\cos\theta`$. Their constant coefficients approximate its semicircle mass within $`4/(M+1)`$. Their $`j`$th coefficients are bounded by $`4((M+1)^{-1}+(\pi j)^{-1})`$. Integrating the polynomial inequalities proves the first statement, including atoms at the endpoints.

The November estimates (30)–(31) give $`b_j\le c_j j(j+1)(j+2)/\sqrt q`$, where $`c_j=d/12`$ for even $`j`$ and $`c_j=\sqrt d/6`$ for odd $`j`$. Since $`d\le4`$, both are at most $`\sqrt d/6`$. Put $`h=(d/q)^{1/8}`$. For $`h\ge1/5`$ the bound by one suffices. Otherwise take $`M=\lfloor h^{-1}\rfloor\ge5`$. Use $`1/(M+1)\le1/j`$ and

```math
\sum_{j=1}^{M}(j+1)(j+2)
=\big((M+1)(M+2)(M+3)-6\big)/3\le M^3\quad(M\ge5).
```

The sum in the inequality, including its factor four, is at most $`\frac23(1+1/\pi) h^4 M^3\le h`$. The constant term is at most $`4h`$. This proves the claim. The elementary finite inequality remains available when the simplified constant exceeds one.

**Other normalizations.** The full Fourier measure at the same scale equals $`(1-1/d)\delta_0+\mu/d`$, so its distance from $`(1-1/d)\delta_0+\sigma/d`$ is exactly $`1/d`$ times the allowed distance. If $`n\gt 0`$, the unit-variance variable is $`Y=\sqrt{q/n}\,X`$. Scaling the two laws first and using the semicircle density bound $`1/\pi`$ gives

```math
D_{\mathrm{K}}(\mathcal L(Y),\sigma)
\le D_{\mathrm{K}}(\mu,\sigma)+\frac2\pi\left|\sqrt{q/n}-1\right|.
```

Indeed, coupling $`Z\sim\sigma`$ with $`\sqrt{q/n}\,Z`$ moves every point by at most $`2|\sqrt{q/n}-1|`$. Hasse gives a uniform $`O(q^{-1/2})`$ scaling correction as $`q`$ grows.

## 2. Independent traces along a separable endomorphism

For $`T=(u,v_T)`$ with $`v_T\ne0`$, let $`A(T)=q+1-\#H_u(k)`$ for the smooth completion of $`H_u:w^2=(x-u)g(x)`$. Over $`E\setminus B`$ the associated rank-two sheaf $`\mathcal V=R^1\pi_*\overline{\mathbf Q}_\ell`$ extends across $`O`$. All Frobenius traces below are geometric, with a fixed complex embedding and $`\ell\ne p,2`$.

**Local models.** The cubic model over the $`u`$-line has discriminant $`16g(u)^2\Delta_0`$ and $`c_4=16(g'(u)^2-9ug(u))`$, where $`\Delta_0=-4a^3-27b^2`$. At a geometric root $`e`$, the map $`u=x(T)`$ has ramification index two. The pulled-back model has type $`I_4`$, with unit $`c_4`$ and nontrivial tame unipotent inertia. At $`O`$ use $`z=-x(T)/y(T)`$ and $`s=1/u`$; then $`s/z^2`$ is a unit with residue one. The model

```math
(sw/z)^2=-(s/z^2)(1-sx)g(x)
```

has good reduction with special fibre $`Y^2=-g(x)`$. The fourth branch section specializes to infinity, distinct from the three simple roots, so its smooth double-cover model extends across this place. In particular $`A(O)=\varepsilon t`$. At a rational puncture $`S=(e,0)`$ the inertia-invariant line has trace $`\chi(g'(e))`$. The tangent cone of the reduced cubic is $`Y^2=g'(e)X^2`$, giving precisely the split/nonsplit sign. We use this last value only for middle-extension trace formulas.

<a id="result-2"></a>

**Proposed Theorem 2.** Let $`\phi:E\to E`$ be a $`k`$-defined separable endomorphism of odd degree $`h\gt 1`$. Fix $`r\ge0`$, put $`B_i=\phi^{-i}B`$, and take the common smooth curve $`U=E\setminus B_r`$. The geometric monodromy of $`\bigoplus_{i=0}^r(\phi^i)^*\mathcal V`$ on $`U`$ is $`SL_2^{\,r+1}`$. For $`K=\mathbf F_Q\supset k`$ let $`A_K`$ be defined using $`Q`$ throughout. If nonnegative integers $`j_0,\ldots,j_r`$ are not all zero and $`R=\prod_i(j_i+1)`$, then

```math
\left|\sum_{T\in U(K)}\prod_{i=0}^r U_{j_i}\!\left(\frac{A_K(\phi^iT)}{2\sqrt Q}\right)\right|
\le 3h^r R\sqrt Q.
```

Divide by $`\#U(K)`$ when it is positive. For fixed $`h,r`$, as $`Q\to\infty`$ the vector of traces divided by $`\sqrt Q`$ has limiting measure $`\sigma^{\otimes(r+1)}`$, also uniformly among admissible curves and endomorphisms. For the repository's $`j=0`$ CM curve, $`\phi=\Psi=[2]+\rho`$, where $`\rho(x,y)=(\beta x,y)`$ and $`\beta`$ is a primitive cube root in $`k`$. Here $`h=3`$ and the two-factor constant is $`9(j_0+1)(j_1+1)`$.

**Proof.** The $`j`$-map has a pole of order four at each point of $`B`$. Thus the elliptic family is nonisotrivial. Igusa's open-image theorem for a nonisotrivial elliptic curve over a finite-constant function field [2] yields geometric Zariski closure $`SL_2`$. More explicitly, the arithmetic image contains an open subgroup of $`SL_2(\mathbf Z_\ell)`$, the quotient by the geometric image is procyclic, and the derived algebraic group of the closure of that open subgroup is $`SL_2`$. The geometric determinant is one. A single unipotent by itself would allow a triangular group. Each pullback also has nonconstant $`j`$ and therefore the same individual closure.

The separable isogeny is étale and permutes $`B`$ since its degree is odd. Hence $`B_0\subset\cdots\subset B_r`$ and $`|B_i|=3h^i`$. Removing more points preserves the earlier monodromy image. At a point of $`B_i\setminus B_{i-1}`$ the earlier factors have trivial inertia and the last factor has an infinite unipotent image. In the Zariski closure this supplies a noncentral element in the last-factor kernel. That kernel is normal in the surjective last projection $`SL_2`$; the conjugates of a nontrivial unipotent generate $`SL_2`$. Induction now gives the full product. This argument excludes finite central identifications as well as diagonal ones.

The tensor product of the indicated symmetric powers has rank $`R`$, weight $`w=\sum_i j_i`$, tame ramification, and zero geometric coinvariants by the product calculation. On the affine genus-one curve $`U`$, $`H_c^0=H_c^2=0`$. The tame Euler characteristic gives $`\dim H_c^1=3h^rR`$. The trace formula and Deligne's weight bound [3] give the stated inequality after division by $`Q^{w/2}`$. At each smooth point the determinant is $`Q`$, so this normalization gives exactly the displayed Chebyshev traces. Hasse gives $`\#U(K)\ge Q+1-2\sqrt Q-3h^r`$. Polynomial approximation on the compact trace cube proves weak convergence. The all-zero multi-index has empirical mean exactly one.

For the CM pair there are three common bad points and six bad only in the second factor. In $`\mathop{\mathrm{Sym}}\nolimits^j\mathcal V\otimes\mathop{\mathrm{Sym}}\nolimits^k\Psi^*\mathcal V`$ their inertia invariant dimensions are $`\min(j,k)+1`$ and $`j+1`$, respectively. At a shared puncture the two nonzero tame logarithms give, up to conjugation, the diagonal unipotent action, so Clebsch–Gordan gives the first dimension. The total Swan conductor is zero and the total Artin conductor is

```math
3\big(R-\min(j,k)-1\big)+6\big(R-j-1\big),\qquad R=(j+1)(k+1).
```

The above $`H_c^1`$ bound uses the common open, hence the different factor $`9R`$. If only literal affine quartic parameters are desired, also omit $`\ker(\phi^r)`$, at most $`h^r`$ geometric points. The same limiting measure follows. This proves independence under uniform averaging over the parameter $`T`$; a selected orbit or a single finite-field fibre is a different sample.

## 3. A cubic character and its determinant

Assume $`q\equiv1\pmod3`$, fix a character $`\xi:k^\times\to\mu_3`$ of exact order three, and use its norm lift over extensions. Let $`f_3`$ have the original convention $`f_3(O)=0`$, $`f_3(P)=\xi(y(P))`$ at affine points. The natural middle-extension trace is instead

```math
b_3=f_3+\delta_O,\qquad S(\psi)=\widehat b_3(\psi)=1+\widehat f_3(\psi).
```

Indeed $`\mathop{\mathrm{div}}\nolimits(y)=\sum_{R\in B}(R)-3(O)`$ and the leading unit of $`y`$ in $`z=-x/y`$ at $`O`$ is $`-1`$, a cube. At the three simple zeros the inertia character has order three. Riemann–Hurwitz gives genus four for the smooth completion of $`z_1^3=y`$. The tame Euler characteristic gives dimension three for either nontrivial character eigenspace. Also $`\xi(-1)=1`$, so $`S(\psi)=S(\psi^{-1})`$. Repeated complex values are compatible with the limiting trace law.

<a id="result-3"></a>

**Proposed Theorem 3 (the finite arithmetic phase).** Put

```math
D_\xi=1+\sum_{x\in k}\xi(g(x)),\qquad |D_\xi|=\sqrt q.
```

For a character $`\psi`$ of $`G`$, form $`S_j(\psi)`$ over $`k_j=\mathbf F_{q^j}`$ using $`\xi\circ N_{k_j/k}`$ and $`\psi(N_E P)`$, where $`N_E P=P+FP+\cdots+F^{j-1}P`$ uses the field automorphism on points. Use $`b_3(O)=1`$ in each extension. Then

```math
\begin{aligned}
L_\psi(T)&=\exp\!\left(\sum_{j\ge1}S_j(\psi)T^j/j\right)\\[0pt]
 &=1+S(\psi)T+D_\xi\overline{S(\psi)}T^2+qD_\xi T^3 .
\end{aligned}
```

In particular $`|S(\psi)|\le3\sqrt q`$ for every character, and $`|\widehat f_3(\psi)|\le3\sqrt q+1`$.

**Proof of degree and common determinant.** Let $`\mathcal L`$ be the ordinary middle-extension sheaf with trace $`b_3`$ on $`E`$. Every unramified rank-one twist retains nontrivial local inertia at $`B`$. Thus $`H^0`$ and $`H^2`$ vanish, $`H^1`$ has dimension three by the Euler formula, and middle-extension purity on the proper curve gives three eigenvalues of absolute value $`\sqrt q`$. The Euler product is $`\det(1-TF\mid H^1)`$, so $`S_j=-\mathop{\mathrm{tr}}\nolimits(F^j)`$, including the minus sign.

Here and in Section 4 we use the following determinant observation. For an ordinary middle extension $`L`$ on $`E`$ with $`H^0=H^2=0`$ after each unramified twist, take a regular nowhere-vanishing invariant differential. The product formula and its unramified-twist rule [4, Appendix C, (C.1), (C.3), (C.4), (C.7)] say that twisting by a Lang character multiplies the global epsilon factor by

```math
\prod_{v\in |E|}\psi(N_E v)^{a_v},
\qquad a_v=\mathop{\mathrm{drop}}\nolimits_v(L)+\mathop{\mathrm{Swan}}\nolimits_v(L).
```

Here $`N_E v`$ denotes the sum of the geometric points in the closed-point orbit, and the Lang character has trace $`\psi`$ on $`E(k)`$. This global epsilon factor is $`\det(-F\mid H^1)`$. For $`\mathcal L`$, $`a_v=1`$ at each branch orbit and zero elsewhere. The three nonzero geometric two-torsion points sum to $`O`$. The multiplier is therefore one, over $`k`$ and over every extension. In particular the leading coefficient of $`L_\psi`$ is independent of $`\psi`$.

**Evaluation of the leading coefficient.** In the Euler product, the coefficient of $`T^3`$ is a sum over rational effective divisors of degree three. The Lang weight of a divisor is $`\psi`$ of the sum of its points, counted with Frobenius orbits and multiplicities. Average over all $`\psi`$. Constancy leaves the leading coefficient on the left. Orthogonality retains precisely the divisors with sum $`O`$ on the right. They form $`|3O|(k)`$, the rational projective lines in the plane cubic model. A divisor meeting $`B`$ has weight zero.

* A nonvertical affine line $`y=mx+c`$ meets $`E`$ in three points with multiplicity. The product of their ordinates is $`\prod_{g(e)=0}(me+c)`$. This follows by evaluating the monic cubics $`g(x)`$ and $`g(x)-(mx+c)^2`$ at $`-c/m`$ for $`m\ne0`$. It includes nonsplit intersections by norms. For $`m=0`$ the weights sum to $`q-1`$. For each $`m\ne0`$ they sum to $`\sum_z\xi(g(z))`$ as $`c`$ varies, since $`-m^3`$ is a cube.
* The vertical line at $`x=z`$ contributes $`\xi(-g(z))=\xi(g(z))`$, with the point $`O`$ contributing one. The line at infinity contributes one.

These contributions total $`q(1+\sum_z\xi(g(z)))=qD_\xi`$. Since the product of the three eigenvalue absolute values is $`q^{3/2}`$, $`|D_\xi|=\sqrt q`$. If the eigenvalues are $`\alpha_i`$, then $`\sum_{i\lt j}\alpha_i\alpha_j=(\prod_i\alpha_i)\overline{\sum_i\alpha_i}/q`$. With $`S=-\sum_i\alpha_i`$, this gives precisely the stated coefficient of $`T^2`$. This also gives a practical determinant calculation from one sum of length $`q`$.

**A divisor proof of constancy.** The cubic determinant also admits a proof without local epsilon factors. Group the coefficient of $`T^3`$ by its rational degree-three divisor class $`L`$. The sections of $`L`$ form a three-dimensional $`k`$-space. If $`L`$ differs from $`\mathcal O(B)=\mathcal O(3O)`$, the evaluation map

```math
H^0(E,L)\longrightarrow H^0(B,L|_B)
```

is an isomorphism: its kernel is $`H^0(E,L(-B))=0`$ by degree zero and nontriviality, and the target has dimension three. Choose a rational section $`s_0`$ nonvanishing at $`B`$ and $`O`$. Such sections exist since at most four proper subspaces over $`k`$ are excluded and $`q\ge7`$; degree-three line bundles are basepoint free. For another section $`s`$ nonvanishing at $`B`$, strong Weil reciprocity [6] for $`y`$ and $`s/s_0`$ identifies the ratio of divisor weights with $`\xi`$ of the norm of $`(s/s_0)|_B`$. At $`O`$, the order of $`y`$ is $`-3`$ and its leading unit $`-1`$ is a cube, so its tame-symbol factors contribute trivial cubic character, also when $`s`$ vanishes at $`O`$. Sections meeting $`B`$ have weight zero. After trivializing by $`s_0`$, the evaluation sums run over the étale cubic algebra $`H^0(B,\mathcal O_B)`$. The norm of its unit group surjects onto $`k^\times`$, so the nontrivial cubic character sums to zero. Passing to projective sections divides by $`q-1`$, as scalars have cubic norm. Every such divisor class contributes zero separately. The surviving class is exactly the line calculation above.

### The cubic trace law

Choose any complex $`u`$ satisfying $`u^3=D_\xi/\sqrt q`$ and put $`Z(\psi)=S(\psi)/(u\sqrt q)`$. The cube-root ambiguity rotates the trace by a central element of $`SU(3)`$ and preserves its Haar distribution. Already at finite $`q`$, $`Z`$ is the trace of a unitary determinant-one matrix: its eigenvalues are $`-\alpha_i/(u\sqrt q)`$. With the zero-at-infinity convention, subtract $`1/(u\sqrt q)`$ from $`Z`$.

<a id="result-4"></a>

**Proposed Theorem 4 (fixed mixed moments).** The geometric convolution group of the cubic middle extension is $`SL_3`$. For $`a_0,b_0\ge0`$, $`j=a_0+b_0\ge1`$, write $`V`$ for its three-dimensional standard representation. Then

```math
\left|\mathbb E_\psi Z^{a_0}\overline Z^{b_0}-
\dim\left(V^{\otimes a_0}\otimes(V^\vee)^{\otimes b_0}\right)^{SL_3}\right|
\le \frac{j3^{j-1}}{\sqrt q}.
```

The expectation is over **all** $`N`$ characters. The normalized measures converge to the trace of Haar $`SU(3)`$ as $`q`$ grows through the admissible fields. For example the limiting values of $`\mathbb E Z^3`$, $`\mathbb E|Z|^4`$ and $`\mathbb E|Z|^6`$ are $`1,2,6`$. The first is sensitive to the arithmetic phase. The support lies in the closed three-cusped region with boundary $`2e^{it}+e^{-2it}`$, the trace locus with two coincident eigenangles.

**Proof.** Use the property-P category on the elliptic curve [5, §1.2], with fibre functor $`H^0`$ and convolution dual $`[-1]^*D_{\mathrm{Verdier}}`$. Property P means cohomology is concentrated in degree zero after every smooth rank-one twist; for $`\mathcal L[1]`$ this follows from the ramification argument above. The singular set $`B`$ has trivial translation stabilizer: a translation preserving $`B`$ is a difference of two of its elements, hence in $`E[2]`$, and must fix the missing point $`O`$ in $`E[2]`$. By [5, Lemma 1.2.6] the connected geometric group acts irreducibly on the three-dimensional fibre.

Every invertible convolution object here is a skyscraper $`\delta_T`$ geometrically. Indeed, the generic-rank formula [5, Lemma 1.2.4] applied to its product with its inverse forces rank zero, and its Euler characteristic is one. In particular the convolution determinant is such a skyscraper. It is Frobenius-stable. Twisting by a Lang character is a tensor functor since a character sheaf pulls back under addition to its external square. The ratio between its determinant at $`\psi`$ and at the trivial character is therefore $`\psi(T)`$. The common determinant in Theorem 3 forces $`T=O`$ by character separation. Thus the geometric group is in $`SL_3`$.

For clarity, a connected reductive subgroup of $`SL_3`$ acting irreducibly in dimension three is $`SL_3`$ or the image of $`SL_2`$ on $`\mathop{\mathrm{Sym}}\nolimits^2`$. The connected centre acts by scalars, so it is trivial. Irreducibility and prime dimension allow just one effective simple factor. Its Lie algebra has dimension at most eight; the simple possibilities are $`A_1`$ and $`A_2`$, with the indicated three-dimensional representations. In the $`A_1`$ case the symmetric bilinear form is unique up to scalar. The whole group, which normalizes its identity component, would preserve that line of forms. The representation would be self-dual up to an invertible object. Such an object translates the singular set, so the only possibility is $`\delta_O`$. At each point of $`B`$ the inertia characters of the convolution dual and the original sheaf are $`\xi^{-1}`$ and $`\xi`$. Inversion on $`E`$ fixes the points and preserves the local tame exponent. The characters differ, which excludes $`A_1`$. Hence the full geometric group is $`SL_3`$.

Give $`\mathcal L[1]`$ the constant Frobenius scalar $`-1/(u\sqrt q)`$ to obtain a pure weight-zero object $`\mathcal M`$ with Fourier trace $`Z`$. The calculation of its determinant places its arithmetic Frobenius in $`SL_3`$, so it acts trivially on all invariant tensors. One may choose algebraic scalars through the fixed coefficient embedding; they have the stated pure weights. A punctual constituent is a character of the geometric group, so here only the unit $`\delta_O`$ can occur. For the tensor in the theorem its multiplicity is the displayed invariant dimension. A nonpunctual simple pure weight-zero perverse sheaf on a curve is a shifted middle extension. Its trace at $`O`$ has absolute value at most its generic rank divided by $`\sqrt q`$. The rank formula for convolution is

```math
\mathop{\mathrm{rk}}\nolimits(M*N)=\mathop{\mathrm{rk}}\nolimits(M)\chi(N)+\chi(M)\mathop{\mathrm{rk}}\nolimits(N).
```

Each factor $`\mathcal M`$ or $`\mathcal M^\vee`$ has rank one and Euler characteristic three, giving total generic rank $`j3^{j-1}`$. Pure proper convolution, property P, and geometric semisimplicity justify the decomposition; equivalently one may sum traces on Frobenius-stable isotypic parts. Fourier inversion at $`O`$ proves the estimate. Normalized dual traces are complex conjugates by purity. Compact support and polynomial approximation in $`z,\bar z`$ give convergence. The sample invariant dimensions follow from the determinant tensor and the Schur–Weyl decomposition in degrees two and three.

For an order $`s\gt 2`$ character more generally, the geometric number of tame branch points is $`3+\mathbf1_{s\nmid3}`$, by the same divisor computation. The cubic case is distinguished by the unramified pole and dimension three. Determining the other convolution groups requires a separate argument.

## 4. A second route to the sixth and all even moments

Let $`C(T)=\sum_P f(P)f(P+T)`$, let $`e_\kappa=\sum_{S\in D}\kappa(S)\delta_S`$ in the group algebra, and extend $`A`$ to the punctures using Section 2. Thus $`A(O)=\varepsilon t`$ and $`A((e,0))=\chi(g'(e))=\varepsilon\kappa((e,0))`$. This section uses the November **elementary** all-torsion autocorrelation formula and the published elliptic convolution machinery. It gives an independent route around the proposed four-dimensional quaternionic group calculation.

<a id="result-5"></a>

**Proposed Proposition 5 (completed trace identity).** On all of $`G`$,

```math
C=q e_\kappa-\varepsilon\,e_\kappa*A,\qquad
X(\psi)^2=1+\widehat P(\psi)\quad(\psi\in\mathscr A),\qquad
P(T)=-\varepsilon A(T)/q.
```

**Proof.** Off $`D`$, the November 28 formula expresses $`C(T)`$ as $`-\varepsilon\sum_{S\in D}\kappa(S)A(T-S)`$, since $`x(T+S)=\tau_S(x(T))`$. At $`O`$ the projected trace is $`\varepsilon(t+d-1)`$, giving $`q-(t+d-1)=N-d`$. Translation by $`D`$ multiplies both sides by $`\kappa`$. Taking Fourier transforms and using $`\widehat C=|\widehat f|^2`$ and $`\widehat e_\kappa=d\,\mathbf1_{\mathscr A}`$ proves the result. The all-torsion projection is essential when $`d\gt 1`$.

**The exact triangle sum.** Define $`C_*=C-ne_\kappa`$, which vanishes on $`D`$. Then

```math
\begin{aligned}
\mathcal T&=\sum_{T,U\in G} C_*(T) C_*(U) C_*(-T-U),\\[0pt]
M_6&=3nd M_4-2d^2 n^3+\mathcal T,\\[0pt]
\theta_3&=\mathbb E_{\mathscr A}(X^2-v)^3=\mathcal T/(d^2q^3).
\end{aligned}
```

Indeed $`M_{2r}=C^{*r}(O)`$, $`e_\kappa^{*2}=de_\kappa`$, $`e_\kappa*C_*=dC_*`$, and $`C_*(O)=0`$. Expanding the cube and eliminating $`(C_*^{*2})(O)`$ by the square yields the formula. Fourier inversion gives the last identity and identifies this $`\theta_3`$ with the centered compressed-matrix residual of November 29.

**Where a main term can occur.** Every nonzero factor in the triangle sum is bounded by $`2d\sqrt q`$ from the elementary trace identity. A fixed curve in $`E\times E`$ defined over the base, or a union with uniformly bounded degree and complexity, has $`O(q)`$ rational points over growing finite extensions. Its total contribution is $`O(d^3q^{5/2})`$. After division by $`d^2q^3`$ this tends to zero. This rules out the proposed explanation by the pointwise contribution of a fixed codimension-one locus. Boundary strata can still enter a cohomological calculation. The invariant responsible for the main term can be found on the elliptic curve itself as follows.

<a id="result-6"></a>

**Proposed Theorem 6 (auxiliary rank-three convolution).** The geometric convolution group of the weight-zero perverse sheaf with trace $`P`$ is $`SO_3`$ in its standard representation, and normalized Frobenius has determinant $`+1`$. For every $`r\ge1`$,

```math
\left|\mathbb E_{\mathscr A} X^{2r}-\frac1{r+1}\binom{2r}{r}\right|
\le \frac{2rd\,4^{r-1}}{\sqrt q}.
```

In particular $`|\mathbb E X^6-5|\le96d/\sqrt q`$. The normalized triangle residual has an explicit estimate. For $`a_1=v-1`$,

```math
|\theta_3-1|\le \frac{54d}{\sqrt q}
       +3|a_1|\left(1+\frac{12d}{\sqrt q}\right)+2|a_1|^3 .
```

**Geometric group.** Let $`j:E\setminus B\hookrightarrow E`$ and use the ordinary middle extension $`j_*\mathcal V`$. Put $`\mathcal P=(j_*\mathcal V)[1]\otimes\mathop{\mathrm{const}}\nolimits(\varepsilon/q)`$. Its trace is exactly $`P`$, with the sign from the shift, and it is pure of weight zero. The ordinary geometric monodromy is $`SL_2`$ by Section 2. Twisting by any unramified rank-one system preserves irreducibility and the absence of invariants and coinvariants, so $`\mathcal P`$ has property P. Its generic rank is two. The three multiplicative punctures each have drop one and Swan zero, giving Euler characteristic three after the shift. The singular set $`B`$ has trivial translation stabilizer, so the connected convolution group acts irreducibly [5, Lemma 1.2.6].

The natural cup-product pairing on $`\mathcal V`$ has multiplier $`q`$. Verdier duality on the base curve contributes the additional Tate twist. Explicitly $`D((j_*\mathcal V)[1])\simeq(j_*\mathcal V)[1](2)`$, and inversion preserves $`\mathcal V`$ since it is pulled back by $`x`$. With the scalar $`\varepsilon/q`$, the convolution self-duality is defined arithmetically. A nondegenerate self-duality form on this absolutely irreducible odd-dimensional representation is symmetric. Thus both the geometric group and the normalized arithmetic action preserve an orthogonal form. The connected group is $`SO_3`$: its proper connected reductive subgroups act reducibly in the standard representation (equivalently, use $`SO_3\simeq PGL_2`$).

The determinant object is a skyscraper as in Section 3. The local conductor of $`j_*\mathcal V`$ is one at each of the same three punctures and zero elsewhere, so (C.7) of [4] again gives a trivial Lang-character multiplier. Thus the determinant is geometrically supported at $`O`$, the full geometric group is $`SO_3`$, and arithmetic Frobenius has a single sign $`\eta\in\{1,-1\}`$. It is important to determine that sign.

**Arithmetic sign from positivity.** Write $`Z_2=\widehat P=X^2-1`$ on $`\mathscr A`$. In tensor powers $`k=1,2,3`$ of the standard three-space, the $`SO_3`$ invariant spaces have dimensions $`0,1,1`$. They are generated in degree two by the metric and in degree three by the volume form. Frobenius acts by $`1`$ on the former and by $`\eta`$ on the latter. Over $`\mathbf F_{q^s}`$ it acts on the latter by $`\eta^s`$: the model is compatible with extension because $`\chi_{q^s}(-1)=\varepsilon^s`$. Use the rational torsion and its allowed set over that field.

For any convolution power $`\mathcal P^{*k}`$, the expectation of its Fourier trace over the allowed coset is the sum of its stalk traces at $`S\in D`$, weighted by $`\kappa(S)`$. This follows directly by character orthogonality. Only the unit at $`O`$ is punctual, since $`SO_3`$ has no nontrivial character. The nonpunctual trace error is at most $`d\mathop{\mathrm{rk}}\nolimits(\mathcal P^{*k})/\sqrt q`$, with generic rank $`2k3^{k-1}`$. Thus on the degree-$`s`$ extension the first three expectations of $`Z_2^k`$ have main terms $`0,1,\eta^s`$ and errors at most $`2d_s,12d_s,54d_s`$ divided by $`q^{s/2}`$, where $`d_s\le4`$.

Now $`(1+Z_2)(Z_2-1)^2\ge0`$ pointwise. Its expansion is $`Z_2^3-Z_2^2-Z_2+1`$, whose expectation tends to $`\eta`$ along odd extension degrees. This forces $`\eta=+1`$ over every starting field, including small fields. The oriented volume tensor therefore accounts for the positive cubic residual. At the base field, centering $`Z_2`$ at $`a_1`$ gives $`\theta_3=\mathbb E Z_2^3-3a_1\mathbb E Z_2^2+2a_1^3`$, yielding the stated bound. Hasse gives $`a_1=O(q^{-1/2})`$.

**All even moments.** The object $`\delta_O\oplus\mathcal P`$ has generic rank two and Euler characteristic four. Its Fourier trace on $`\mathscr A`$ is $`X^2`$. Under the double cover $`SL_2\to SO_3`$, $`1\oplus V_3`$ pulls back to $`W\otimes W`$ for the standard two-space $`W`$. Consequently the $`r`$th tensor power has $`\dim(W^{\otimes2r})^{SL_2}=\binom{2r}{r}/(r+1)`$ invariant lines counted with multiplicity, all with arithmetic eigenvalue one. Its generic rank is $`2r4^{r-1}`$. The same allowed projection and stalk estimate give the theorem. This also supplies $`|X|\le2`$ independently: for each Lang twist the three unit-modulus eigenvalues of the auxiliary fibre have determinant one and preserve the symmetric form, so their trace is in $`[-1,3]`$; alternatively $`|\widehat P|\le3`$ suffices in Proposition 5. When $`\varepsilon=-1`$, $`f(-P)=-f(P)`$ supplies the spectral sign symmetry, so these even moments already give the signed semicircle law. For $`\varepsilon=1`$, signed odd moments in Theorem 1 still use the November argument. A proof of the triangle limit using only point counting and ordinary cohomology, without a convolution category, remains open here.

## 5. Reproducible checks and formal proof coverage

![Two different averages over the field of 1,009 elements. Left, a point of the CM curve runs through the common smooth locus. Right, a character runs through the full group dual of a different curve. The red boundary is the trace image boundary of SU(3) after the explicit phase correction. Details are given in the verification section.](trace_distributions.png)

The [finite checker](../../computational-checks/verify_ordinate_laws.py) reuses the November 28 field arithmetic and elliptic group law. Its [record](finite_checks.json) contains the curve coefficients, signed integers, field labels, and finite examples. From the repository root run

```sh
python computational-checks/verify_ordinate_laws.py
```

| Calculation | Performed checks |
| ------------------------- | ------------------------------------------------- |
| Quadratic and triangle identities | 383 models over 12 fields, including all nonsingular short models over fields of sizes 5, 7, 11 and 13, examples in sizes 25 and 49, both signs of $`\chi(-1)`$, and $`d=1,2,4`$. The exact test compares the direct labeled triangle sum with the squared norm of the triple convolution of $`f`$. |
| Joint traces | 54 CM models over nine fields. Integer symmetric-power trace sums for six bidegrees and one triple degree were checked against the squared finite bounds. These tests exercise the formulas at small $`q`$; they do not test asymptotic independence statistically. |
| Cubic determinant | The exact norm $`D_\xi\overline{D_\xi}=q`$ was checked on 246 models. The complete polynomial was independently checked on all 42 nonsingular short models over $`\mathbf F_7`$, covering 336 group characters counted model by model. |
| Numerical illustrations | The checker computes empirical quadratic CDF distances from all compressed eigenvalues. The figure uses $`q=1009`$, with 1,029 eligible points of $`y^2=x^3+7`$ for the pair, and all 987 characters of $`y^2=x^3+3x+1`$ for the cubic spectrum. Here $`D_\xi=27+35\omega`$, with $`\omega=e^{2\pi i/3}`$ in the checker's convention. |

For the 987 characters in the figure, the rotated empirical third moment is $`0.946848+0.005428i`$. The fourth and sixth radial moments are $`1.946577`$ and $`5.914027`$, respectively, compared with the Haar values $`1,2,6`$ for these three tests. These are floating-point summaries for one curve.

The cubic checker works in $`\mathbf Z[\omega][E(\mathbf F_7)]`$. For extension degree $`j`$, let $`F_j`$ be the sum of the cubically weighted points of $`E(\mathbf F_{7^j})`$ pushed to the base by the elliptic norm. If $`F_1^\dagger(P)=\overline{F_1(-P)}`$, it verifies coefficient by coefficient that

```math
F_1^{*2}+F_2=2D_\xi F_1^\dagger,\qquad
F_1^{*3}+3F_1*F_2+2F_3=6qD_\xi\,\delta_O .
```

These are the Newton coefficient formulas for the Euler product. They verify every character simultaneously using independent extension counts, including nonsplit Frobenius orbits. Sample sizes count models, including isomorphic curves. The finite numerical tests of the discrepancy bound are illustrative; its simplified constant can exceed one at these sizes.

For a finite example of the sign issue, the quadratic curve $`y^2=x^3+3x`$ over $`\mathbf F_5`$ has $`(N,d)=(10,2)`$, $`M_4=160`$, $`M_6=3200`$ and $`\mathcal T=-384`$. The positive limiting normalized residual permits negative finite triangle sums. For a cubic example, $`y^2=x^3+2`$ over $`\mathbf F_7`$ has $`D_\xi=3+2\omega`$ and $`\#E(k)=9`$. Its leading $`L`$-coefficient is $`21+14\omega`$ for all nine characters.

**Lean 4.** The [formal project](../../formal/README.md) uses Lean 4.19.0 and a pinned Mathlib commit. It checks the chord slope calculation, quartic affine fibre counts, finite reindexing, the quadratic-character Gram matrix and exact auxiliary energy, the odd-order twist-pair parameter expression $`4q^2+2q`$, signed translations and block compression, and both the even-size rank and general corank bound over the rationals. Three kernel-reduced examples count elliptic points and quartic fibres over the field of seven elements, including a full rational two-torsion case. All 24 declarations passed their axiom audit in the 2 December verification update. The added `auxiliary_energy_with_zeros` theorem treats an arbitrary function with zeros over any finite field of odd characteristic. It gives the all-parameter auxiliary energy with its explicit zero-count correction; passage to only the smooth auxiliary parameters still requires the stated boundary subtraction. The source distinguishes the actual finite-field inputs from the geometric interfaces. A general formal bridge from the elliptic group law, its midpoint and exceptional cases, and Fourier Parseval to the twist-pair parameter expression is still required for end-to-end certification of the original curves. The sheaf-theoretic results above are written mathematical arguments.

**Open questions.** In the cubic proof, the determinant has both a local-conductor argument and a calculation in the plane linear system. In the auxiliary $`SO_3`$ proof arithmetic orientation can be checked separately by tracing the normalization through odd extensions. Sharpening the quantitative interval constant, and giving an ordinary-cohomological proof of the triangle asymptotic with no convolution-category input, remain substantive questions.

## References

1. C. David, A. Gafni, A. Malik, N. Prabhu and C. Turnage-Butterbaugh, “Extremal primes for elliptic curves without complex multiplication,” §2, Lemma 2.1. The lemma states both approximation constants used in Theorem 1. [Author manuscript](https://pure.mpg.de/pubman/item/item_3277669_2/component/file_3277672/proc14748_AM.pdf).
2. A. Bandini, I. Longhi and S. Vigni, “Torsion points on elliptic curves over function fields and a theorem of Igusa,” Theorem 1.3. [Author manuscript](https://www.mat.unical.it/~bandini/igusa.pdf).
3. P. Deligne, “La conjecture de Weil. II,” *Publications Mathématiques de l'IHÉS* **52** (1980), 137–252, especially §3.3. [Article](https://www.numdam.org/articles/10.1007/BF02684780/).
4. A. Forey, J. Fresán and E. Kowalski, *Arithmetic Fourier transforms over finite fields: generic vanishing, convolution, and equidistribution*. The appendix on epsilon factors, including (C.7), also records the Euler–Poincaré formula. [arXiv](https://arxiv.org/abs/2109.11961).
5. B. Collas, M. Dettweiler, S. Reiter and W. Sawin, “Monodromy of elliptic curve convolution, seven-point sheaves of $`G_2`$-type, and motives of Beauville type,” *J. reine angew. Math.* **784** (2022), 1–26. We use Proposition 1.2.2 and Lemmas 1.2.4–1.2.6 in the arXiv numbering, before the restriction to the complex analytic setting. [arXiv](https://arxiv.org/abs/1803.05883).
6. L. Jain, *Weil pairing*, Theorem 1.2, strong Weil reciprocity in tame-symbol form. [Lecture notes](https://www.math.uwaterloo.ca/~djao/co690.2007/weil.pdf).
7. B. Grove and H. Saad, “Hypergeometric distributions and joint families of elliptic curves,” *Research in the Mathematical Sciences* **12** (2025), article 74. A related product-monodromy method appears in their work on pairs of elliptic families. [Article](https://doi.org/10.1007/s40687-025-00554-2).

**Repository sources.** [November 27, local models and the six new poles](../2026-11-review/RESEARCH_REVISION.md), [November 28, all-torsion autocorrelation and compression](../2026-11-28-twist-torsion/TWIST_TORSION.md), [November 29, Chebyshev estimates and the centered sixth moment](../2026-11-29-individual-higher-moments/INDIVIDUAL_AND_HIGHER_MOMENTS.md). Manuscript and figure under the repository's CC BY 4.0 terms. Code under its MIT terms.
