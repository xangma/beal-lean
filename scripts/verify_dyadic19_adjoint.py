# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Compute the local Weil pairing against normalized eta using the adjoint of the bitangent map.

The adjoint preimage alpha is the product of integral witnesses 49, 504, 547.
For a class d in H¹(k,W) its pairing with eta is the product over the six
dyadic factors of (j(d)_P,alpha)_P. Shapiro and the adjoint j*e_s=s identify
jj* with multiplication over the 16 nonorthogonal neighbors. The normalized
eta has the rotated boundary gamma times -1 at the octics with residues 0
and phi, as recovered from the reciprocity certificate and its 23/71 probes.

In the local scalar field use theta=(1+sqrt(kappa)/phi)/2, theta²-theta=2-3phi.
For --evaluate supply a JSON object with keys r01,r10,r11,o0,o2,o3. Each value
is [x0,x1], two increasing rational coefficient arrays in the compact generator
xi. They represent the restricted local coordinate x0+x1*theta. On rational
factors r labels the nonsquare bits of beta,gamma. The three octics o0,o2,o3
have xi residues 0,phi,1+phi. --pari-output exports the model, rho and the Hilbert
function. Load verify_middle19_reciprocity.gp for its local norm-character helpers.
"""

import argparse
import json
import subprocess
import sys
from math import prod
from pathlib import Path
from tempfile import TemporaryDirectory

from flint import acb_poly, ctx, fmpq, fmpq_mat, fmpq_poly, fmpz_mat

from verify_canonical19 import HERE, check
DATA = HERE.parent / "data"
from verify_compact19 import pari_poly, verify as compact_field
from verify_middle19_incidence import conjugate_models, read_data, root_polynomial


WITNESSES = (49, 504, 547)  # One-based indices in StrictClassSpan19.json.
RHO_C = [-2, -1, -2, 1, -3, -1, -2, 0, 2, 2, -2, -4, -1, 0, -1, -4, 2, 0, -1, -3, 1, 2, -3, 3, 3, -3, -1, 1, -2, 2, -3, 2, 1, 1, -1, -3, 2, 0, 2, 0, 3, -2, -1, 3, 1, -3, 2, 2, 3, -3, 2, -4, -3, 1]
RHO_Y = [-3, 2, -1, -3, -1, 2, 3, 1, 3, 0, 2, -2, 2, -4, 2, -3, 3, -4, -2, -2, 0, 0, 3, -3, 1, 1, -3, -3, -2, 0, -2, -1, -1, -2, -1, 1, 2, -3, -4, 3, -4, 2, -1, -4, 3, -4, 1, 0, -2, 0, -1, -3, 3, -1]
KEYS = ("r01", "r10", "r11", "o0", "o2", "o3")


def reference_basis_map(data):
    action = fmpz_mat(data["multiplication_by_xi_columns"]).transpose()
    v = fmpz_mat([[1]] + [[0]] * 53)
    powers = []
    for _ in range(54):
        powers.append(v.entries())
        v = action * v
    to_power = fmpq_mat(fmpz_mat(powers).transpose()).inv()

    def polynomial(coords):
        return fmpq_poly((to_power * fmpq_mat([[n] for n in coords])).entries())

    return polynomial


def representatives():
    data = json.loads((DATA / "StrictClassSpan19.json").read_text())
    polynomial = reference_basis_map(data)
    modulus = fmpq_poly(json.loads((DATA / "CompactBitangent19.json").read_text())["polynomial"])
    alpha = fmpq_poly([1])
    for i in WITNESSES:
        alpha = alpha * polynomial(data["elements"][i-1]) % modulus
    return alpha, polynomial(RHO_C), polynomial(RHO_Y)


def adjoint_numerator(alpha):
    # j sends w to the word <w,s>. Its adjoint sends each basis e_s to s.
    # Thus jj* multiplies alpha_t for exactly the 16 points not orthogonal to s.
    with ctx.workprec(12000):
        models = conjugate_models(read_data())
        roots = [r for model in models for r in model.compact]
        poly = acb_poly(alpha)
        accum = acb_poly([])
        for side, model in enumerate(models):
            lines = [set(indices) for indices, _ in model.spread + model.residual]
            values = [poly(r) for r in model.compact]
            for i in range(27):
                neighbors = [j for j in range(27) if not any(i in line and j in line for line in lines)]
                check(len(neighbors) == 16, "invalid symplectic neighborhood")
                pos = 27*side + i
                accum += prod(values[j] for j in neighbors) * root_polynomial(roots[:pos] + roots[pos+1:])
        result = []
        for i in range(54):
            z = accum[i]
            n = z.real.unique_fmpz()
            check(z.imag.contains(0) and n is not None, "adjoint polynomial coefficient not isolated")
            result.append(int(n))
    # Galois invariance and integrality put the numerator in Z[xi]. The denominator is f'(xi).
    return result


HILBERT_GP = r"""
rho_symbol(n,pr,a,b) = {
  my(va=nfeltval(n,a,pr),vb=nfeltval(n,b,pr));
  if(vb%2,
    if(va%2,b=-a*b,my(temp=a);a=b;b=temp);
  );
  my(e=pr.e,modulus=idealpow(n,pr,2*e+1),bid=idealstar(n,modulus,2));
  my(unit,v=nfeltval(n,pr[2],pr,&unit),t=nfeltdiv(n,unit,pr[2]));
  my(one=nfalgtobasis(n,1),phi=nfalgtobasis(n,(1+rootfive)/2));
  my(z=nfalgtobasis(n,a)); z*=denominator(z)^2;
  my(word=local_word(n,pr,bid,z),character=norm_character(n,pr,bid,small_unit(n,pr,modulus,b),t,one,phi));
  (-1)^hammingweight(bitand(word,character));
};
rho_norm(u,v) = u^2 + u*v - (2-3*(1+rootfive)/2)*v^2;
\\ Steinberg and corestriction only use the two norms in a common quadratic algebra.
rho_symbol_with_norms(n,pr,x0,x1,c,y,nx,nr) = {
  if(!nx || !nr,error("Both Hilbert arguments must be nonzero"));
  if(!x1,return(rho_symbol(n,pr,x0,nr)));
  if(!y,return(rho_symbol(n,pr,nx,c)));
  my(d=c*x1-y*x0);
  if(!d,return(rho_symbol(n,pr,nx,-y*x1)));
  rho_symbol(n,pr,nx,d*x1)*rho_symbol(n,pr,-y*d,nr);
};
rho_relative_symbol(n,pr,x0,x1,c,y) = rho_symbol_with_norms(n,pr,x0,x1,c,y,rho_norm(x0,x1),rho_norm(c,y));
rho_hilbert(n,pr,x0,x1) = rho_relative_symbol(n,pr,x0,x1,adjointc,adjointy);
"""


CHECK_GP = r"""
certify_adjoint()={
  my(n=compactnf,one=Mod(1,compactbit),xi=Mod(x,compactbit),phi=(1+rootfive)/2,nu=2-3*phi);
  if(phi^2*(1+4*nu)!=-3*(1+5*phi),error("Wrong scalar field"));
  my(k=lift(sqrt(-19/5+O(2^128)))); if(k%4!=1,k=-k);
  my(prec=valuation(5*k^2+19,2)-1,coeff=rootfive*gamma1,g=gamma0+k*coeff);
  my(adj=Mod(Polrev(adjointnum),compactbit)/Mod(deriv(compactbit),compactbit));
  if(denominator(nfalgtobasis(n,adj))!=1,error("Nonintegral adjoint value"));
  my(norm=rho_norm(adjointc,adjointy),rows=List(),oct=List(),seen=List(),answer=1);
  foreach(idealprimedec(n,2),pr,
    my(e=pr.e,v=nfeltval(n,adjointalpha,pr),sign=1,key);
    if(pr.f!=2 || (e!=1 && e!=8) || v%2,error("Invalid dyadic place or odd valuation"));
    if(nfeltval(n,coeff,pr)+e*prec<=nfeltval(n,g,pr)+2*e,error("Insufficient rotation precision"));
    if(e==8,
      my(labels=select(t->nfeltval(n,xi-[0,1,phi,1+phi][t+1],pr)>0,[0,1,2,3]));
      if(#labels!=1,error("Ambiguous residue factor"));
      key=Str("o",labels[1]); if(labels[1]==0 || labels[1]==2,sign=-1);
      listput(oct,rho_symbol(n,pr,2,adjointalpha)),
      key=Str("r",!nfislocalpower(n,pr,beta,2),!nfislocalpower(n,pr,g,2))
    );
    if(!nfislocalpower(n,pr,adj*g*sign,2),error("Adjoint fails at ",key));
    if(nfeltval(n,norm,pr)!=0 || !nfislocalpower(n,pr,norm*adjointalpha,2),error("Norm fails at ",key));
    listput(rows,[key,v]);listput(seen,key);
    if(type(restrictedvalues)=="t_VEC",
      my(kid=select(i->restrictedkeys[i]==key,[1..6]),u=restrictedvalues[kid[1]]);
      my(value=rho_hilbert(n,pr,u[1],u[2])); answer*=value;print("HILBERT ",key," ",value);
    );
  );
  if(Set(Vec(seen))!=Set(["r01","r10","r11","o0","o2","o3"]),error("Incomplete place list"));
  if(vecsort([oct[1]*oct[2],oct[1]*oct[3],oct[2]*oct[3]])!=[-1,-1,1],error("Incorrect pairings with fixed-plane uniformizers"));
  print("ADJOINT VALUATIONS ",Vec(rows));
  if(type(restrictedvalues)=="t_VEC",print("DYADIC TATE SIGN ",answer));
  print("CERTIFIED ADJOINT AND SIX LOCAL NORMS");
};
iferr(certify_adjoint(),failure,print(failure);quit(1));
"""


# For nonzero a,b with rho=aX+b, the Steinberg identity
# {-aX/b,1+aX/b}=0 gives cor{X,rho}={NX,b}+{-a/b,Nrho}.
# This evaluates the restricted pairing in the original degree-54 field.


def modpoly(poly):
    return f"Mod({pari_poly(poly)},compactbit)"


def verify(args):
    alpha, c, y = representatives()
    definitions = "".join(f"{name}={modpoly(poly)};\n" for name, poly in
                          (("adjointalpha", alpha), ("adjointc", c), ("adjointy", y)))
    hilbert = HILBERT_GP
    script = definitions + f"adjointnum={adjoint_numerator(alpha)};\n" + hilbert
    if args.evaluate:
        rows = json.loads(args.evaluate.read_text())
        check(set(rows) == set(KEYS), "supply all six dyadic factors")
        inputs = []
        for key in KEYS:
            pair = rows[key]
            check(len(pair) == 2 and all(isinstance(a, list) and len(a) <= 54 for a in pair),
                  f"invalid scalar-extension polynomial at {key}")
            inputs.append("[" + ",".join(modpoly(fmpq_poly(list(map(fmpq, a)))) for a in pair) + "]")
        script += f"restrictedkeys={json.dumps(KEYS)};\nrestrictedvalues=[{','.join(inputs)}];\n"
    with TemporaryDirectory() as directory:
        work = Path(directory)
        boundary = work / "boundary.json"
        subprocess.run([sys.executable, "-B", str(HERE / "verify_connecting19.py"), "--output", str(boundary)], check=True)
        model = work / "model.gp"
        compact_field(model, boundary, rotation=True)
        checks = work / "checks.gp"
        checks.write_text(script + CHECK_GP)
        flags = work / "helpers.gp"
        flags.write_text("beal19_helpers_only=1;\n")
        run = subprocess.run([args.gp, "-fq", "-s", "260000000", str(model), str(HERE / "verify_bitangent19_arithmetic.gp"),
                              str(flags), str(HERE / "verify_middle19_reciprocity.gp"), str(checks)], stdin=subprocess.DEVNULL, capture_output=True, text=True)
        check(run.returncode == 0 and "CERTIFIED ADJOINT AND SIX LOCAL NORMS" in run.stdout.splitlines(),
              f"PARI certificate failed.\n{run.stdout[-500:]}\n{run.stderr[-500:]}")
        for line in run.stdout.splitlines():
            if line.startswith(("ADJOINT ", "CERTIFIED ", "HILBERT ", "DYADIC TATE SIGN ")):
                print(line)
        if args.pari_output:
            args.pari_output.write_text(model.read_text() + "beal19_helpers_only=1;\n" + definitions + hilbert)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gp", default="gp")
    parser.add_argument("--pari-output", type=Path)
    parser.add_argument("--evaluate", type=Path)
    verify(parser.parse_args())
