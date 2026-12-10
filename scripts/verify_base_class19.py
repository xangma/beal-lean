# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Verify h(F)=1 and the two-primary class group of F(sqrt(-19))."""

import argparse
from collections import Counter
import json
from pathlib import Path
import subprocess

from flint import arb, ctx

BOUND = 450_000
DISCRIMINANT = 2**24 * 3**8 * 5**9 * 19**14
HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
GP = r"""
default(parisizemax, 1000000000);
default(realbitprecision, 192);
verify() = {
  my(disc, basis=nfbasis(f,&disc));
  if(!polisirreducible(f) || disc!=expected, error("Wrong field discriminant or reducible equation"));
  my(n=nfinit([f,basis]));
  if(n.sign!=[6,6],error("Wrong signature"));
  my(b=bnfinit(n,1), count=0);
  my(ram=select(P->P.e%2,idealprimedec(n,19)), units=concat([-1],Vec(b.fu)));
  if(vecsort(apply(P->[P.e,P.f],ram))!=[[1,1],[3,1]],error("Wrong ramified primes above 19"));
  foreach(units,u,
    if(denominator(nfalgtobasis(n,u))!=1 || abs(nfeltnorm(n,u))!=1,error("Invalid subfield unit")));
  my(symbols=matrix(#units,8,i,j,if(j<=6,nfeltsign(n,units[i])[j]<0,
       nfhilbert(n,-19,units[i],ram[j-6])<0)));
  if(matrank(Mod(symbols,2))!=6,error("Wrong lower bound on the quadratic unit norm index"));
  my(k=polredabs(polcompositum(x^2-x-1,x^2+19)[1]), small=bnfinit(k,1));
  if(small.disc!=9025 || small.cyc!=[4] || bnfcertify(small)!=1,error("Invalid biquadratic class group"));
  forprime(p=2,bound-1,
    my(places=idealprimedec(n,p,logint(bound-1,p)));
    foreach(places,P,
      my(q=p^P.f, gen=bnfisprincipal(b,P,7)[2]);
      if(q>=bound || idealnorm(n,P)!=q,error("Invalid prime norm"));
      if(idealfactorback(n,gen)!=idealhnf(n,P),error("Invalid principal generator at ",p));
      print("N ",q); count++));
  print("CERTIFIED ",count);
};
iferr(verify(),err,print(err);quit(1));
quit(0);
"""


def certify_prime_ideals(gp):
    polynomial = json.loads((DATA / "CubicTower19.json").read_text())["reduced_F"]["polynomial"]
    source = f"f=Polrev({polynomial});expected={DISCRIMINANT};bound={BOUND};\n" + GP
    result = subprocess.run([gp, "-fq"], text=True, input=source, capture_output=True)
    if result.returncode or not result.stdout.endswith("CERTIFIED 37875\n"):
        raise RuntimeError((result.stdout + result.stderr)[-1500:])
    norms = Counter(int(line[2:]) for line in result.stdout.splitlines() if line.startswith("N "))
    if sum(norms.values()) != 37875 or len(norms) != 17127:
        raise ValueError("Unexpected enumeration of prime ideals")
    return norms


def verify(gp):
    norms = certify_prime_ideals(gp)
    ctx.prec = 128
    width = arb(BOUND).log()
    prime_sum = arb(0)
    for norm, count in norms.items():
        log_norm = arb(norm).log()
        power, exponent = norm, 1
        while power < BOUND:
            prime_sum += 4 * count * log_norm / (power + 1) * (1 - exponent * log_norm / width)
            power *= norm
            exponent += 1
    pi = arb.pi()
    arch = (
        arb(DISCRIMINANT).log() - 18 * (arb.const_euler() + (4 * pi).log()) - 6
        + (18 * pi**2 / 4 + 12 * arb(2).log()) / width
    )
    if not prime_sum - arch > arb(27) / 1000:
        raise ValueError("The unconditional class-group generation test failed")
    print(f"Verified {sum(norms.values())} principal prime ideals of norm below {BOUND}.")
    print(f"Prime sum {prime_sum.str(24)}, archimedean upper bound {arch.str(24)}.")
    print(f"Corollary 5.2 margin {(prime_sum-arch).str(24)}. The ordinary class number is one.")
    print("Verified six independent unit norm symbols and the cyclic order-four biquadratic class group.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gp", default="gp")
    verify(parser.parse_args().gp)
