#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Exact finite checks of weighted Gram identities and individual fourth moments.

Reuses the established Field and Curve arithmetic
helpers; it is not an independent implementation of finite-field arithmetic.
All displayed algebraic identities and inequalities are checked with integers.
"""
import argparse
from collections import Counter
import hashlib
import platform
import json
from pathlib import Path
import random
import sys
import time
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_twist_torsion import Field, Curve


def moments(E):
    L=E.convolution_matrix()
    C=E.F.epsilon*(L @ E.f)
    return int(C @ C), L

def data(E):
    F=E.F
    A=E.auxiliary_traces()
    h={u:F.chi[E.g[u]] for u in A}
    Bs={None:A}; taus={None:{u:u for u in A}}
    for S in E.D[1:]:
        e=S[0]
        taus[S]={u:F.add[e][F.mul[E.derivative(e)][F.inv[F.sub[u][e]]]] for u in A}
        Bs[S]={u:F.chi[F.sub[u][e]]*E.cubic_trace(e,u) for u in A}
    Ws={S:sum(h[u]*A[u]*Bs[S][u] for u in A) for S in E.D}
    Zs={S:sum(A[u]*Bs[S][u] for u in A) for S in E.D[1:]}
    return A,h,Bs,taus,Ws,Zs

def main():
    if not __debug__:
        raise SystemExit('Assertions must remain enabled; do not use Python -O.')
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,default=Path(__file__).resolve().parents[1]/
                        'research/2026-11-29-individual-higher-moments/individual_fourth_results.json')
    args=parser.parse_args()
    digest=hashlib.sha256()
    counts=Counter(); by_field=[]; examples=[]; spectral_done=set()
    max_ratios={'weighted_entry':0.0,'symmetric_square_remainder':0.0,'difference_by_d':{}}
    start=time.monotonic()
    for p,modulus,sample_count in [(p,[0,1],None) for p in [5,7,11,13,17,19]]+[(5,[2,0,1],None),(7,[1,0,1],64),(5,[1,1,0,1],64)]:
        F=Field(p,modulus);q=F.q
        all_models=[(a,b) for a in range(q) for b in range(q) if F.nonsingular(a,b)]
        if sample_count is None:
            models=all_models
        else:
            rng=random.Random(20261129+q); models_set=set()
            while len(models_set)<sample_count:
                ab=rng.choice(all_models); models_set.add(ab);models_set.add(F.twist(*ab))
            models=sorted(models_set)
        fc=Counter()
        for a,b in models:
            E=Curve(F,a,b);Et=Curve(F,*F.twist(a,b));d=E.d;s=q+1-d;t=E.t;n=E.N-d
            M,L=moments(E);Mt,_=moments(Et)
            A,h,Bs,taus,Ws,Zs=data(E)
            At,ht,Bst,taust,Wst,Zst=data(Et)
            assert Et.t==-t and Et.d==d
            for S in E.D:
                St=None if S is None else (F.mul[F.delta][S[0]],0)
                assert Wst[St]==-Ws[S]
                if S is not None:assert Zst[St]==Zs[S]
                for u in A:
                    ut=F.mul[F.delta][u]
                    assert h[taus[S][u]]==h[u]
                    assert Bs[S][u]==E.kappa[S]*A[taus[S][u]]
                    assert At[ut]==A[u] and ht[ut]==-h[u]
                    assert Bst[St][ut]==Bs[S][u]
                    fc['weighted_torsion_parameter_checks']+=1
                assert Ws[S]**2<=64*q**3
                max_ratios['weighted_entry']=max(max_ratios['weighted_entry'],abs(Ws[S])/q**1.5)
            for S in E.D:
                for T in E.D:
                    assert sum(h[u]*Bs[S][u]*Bs[T][u] for u in A)==Ws[E.add(S,T)]
                    fc['weighted_gram_pairs']+=1
            Fu={u:sum(Bs[S][u] for S in E.D) for u in A}
            H=sum(Ws.values()); Z=sum(Zs.values())
            assert sum(h[u]*Fu[u]**2 for u in A)==d*H
            assert M-Mt==-4*d*s*t+2*d*H
            assert M==d*(s*(2*s+d)-2*s*t+Z+H)
            R0=sum(h[u]*(A[u]**2-q) for u in A)
            assert R0==Ws[None]+q*t
            assert R0**2<=36*q**3
            max_ratios['symmetric_square_remainder']=max(max_ratios['symmetric_square_remainder'],abs(R0)/q**1.5)
            R=R0+sum(Ws[S] for S in E.D[1:])
            assert R**2<=(8*d-2)**2*q**3
            assert M-Mt==-2*d*(2*s+q)*t+2*d*R
            assert (M-Mt)**2<=(16*d*d+8*d)**2*q**3
            old=max_ratios['difference_by_d'].get(str(d),0.0)
            max_ratios['difference_by_d'][str(d)]=max(old,abs(M-Mt)/q**1.5)
            if n:
                residual=M//d-2*n*n-d*s-(2*n-q)*t
                assert M%d==0
                assert residual==Z+R0+sum(Ws[S] for S in E.D[1:])
                assert residual**2<=(16*d-10)**2*q**3
                # Exact identity for individually unit-variance spectral normalization.
                assert M==d*(2*n*n+d*s+(2*n-q)*t+residual)
                if q in (11,25,49,125) and (q,d) not in spectral_done:
                    reps=[];seen=set()
                    for P in E.points:
                        if P in seen:continue
                        reps.append(P);seen.update(E.add(P,S) for S in E.D)
                    ri=[E.index[P] for P in reps]
                    K=L[np.ix_(ri,ri)]
                    vals=np.linalg.eigvalsh(d*K.astype(float) if F.epsilon==1 else -1j*d*K)
                    normalized=vals/np.sqrt(d*n)
                    assert abs(float(np.mean(normalized**2))-1)<1e-11
                    assert abs(float(np.mean(normalized**4))-M/(d*n*n))<1e-10
                    assert abs(float(np.mean(normalized)))<1e-11
                    spectral_done.add((q,d));fc['spectral_normalizations']+=1
            else:
                assert M==0;fc['zero_function_models']+=1
            digest.update(json.dumps([q,a,b,M,Mt,Ws[None],Z,R0],separators=(',',':')).encode())
            fc['models']+=1;fc[f'd_{d}']+=1
            if (q,a,b) in [(7,0,2),(11,0,1),(11,1,0),(19,1,1),(25,1,1)]:
                examples.append(dict(q=q,a=a,b=b,d=d,N=E.N,t=t,M4=M,twist_M4=Mt,difference=M-Mt,W0=Ws[None],weighted_off_diagonal={str(S):Ws[S] for S in E.D[1:]},R0=R0,Z=Z,unit_variance_fourth=None if not n else M/(d*n*n)))
        counts.update(fc)
        by_field.append(dict(q=q,modulus=modulus,scope='exhaustive' if sample_count is None else 'deterministic model sample; each model checked with its twist',**fc))
        print(q,dict(fc),'PASS',flush=True)
    result=dict(
        source_revision='439338755f3f5a0dfc68ca410a8e0352c89b941e',
        python=platform.python_version(),numpy=np.__version__,
        checker_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        arithmetic_sha256=hashlib.sha256(Path(__file__).with_name('verify_twist_torsion.py').read_bytes()).hexdigest(),
        data_sha256=digest.hexdigest(),
        scope='Finite verification with reused arithmetic helpers; not a formal proof or independent arithmetic implementation.',
        counts=dict(counts),by_field=by_field,examples=examples,max_ratios=max_ratios,
        all_passed=True,elapsed_seconds=round(time.monotonic()-start,3))
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'counts':result['counts'],'all_passed':True,'output':str(args.output),'elapsed_seconds':result['elapsed_seconds']},indent=2))

if __name__=='__main__':
    main()
