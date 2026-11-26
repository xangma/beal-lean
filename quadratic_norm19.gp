\\ A quadratic representative in the relative quartic algebra F[X]/Q.
q_monic_norm(a,b,{s=s1},{t=s2}) = {
  my(A=-a^3+2*a*b+2*s*a-8,B=b^2-a^2*b+2*s*b+s^2-4*t);
  B^2-a*A*B+b*A^2;
};

q_discriminant_identity() = {
  my(s='qs,t='qt,i='qw0,j='qw1,k='qw2);
  my(X=varhigher("norm_variable",x), e=varhigher("cubic_variable",X));
  my(f=e^3-s*e^2+t*e-1, p=lift(Mod(e*(i+j*e+k*e^2)^2,f)));
  my(S=(X^2-s)/2, h=i-S*j-(X+s*S+t)*k, q=X^4-2*s*X^2-8*X+s^2-4*t);
  my(d=polcoef(p,1,e)^2-4*polcoef(p,0,e)*polcoef(p,2,e));
  if(polresultant(q,h,X)!=d,error("Universal quadratic representative identity"));
  my(a='qa,b='qb, A=-a^3+2*a*b+2*s*a-8,B=b^2-a^2*b+2*s*b+s^2-4*t);
  if(lift(Mod(q,X^2+a*X+b))!=A*X+B || polresultant(q,X^2+a*X+b,X)!=q_monic_norm(a,b,s,t),
    error("Universal monic norm formula"));
  if(subst(q,X,-t/2)!=(t^2/4-s)^2,error("Linear norm multiplier"));
};

\\ Check every lift of each point of P^2(F_4) with coefficients in K_2.
\\ The two free coordinates vary by 2U and 2V after normalizing the first unit.
q_subfield_disk(pr,A,B,C,chart,U,V) = {
  my(h=[A,B,C],free=select(i->i!=chart,[1,2,3]));
  h[free[1]]+=2*U; h[free[2]]+=2*V;
  my(R=polresultant(Q,h[1]+h[2]*x+h[3]*x^2,x),n=polcoef(polcoef(R,0,U),0,V));
  my(v=nfeltval(F0,n,pr),margin=+oo,reference=if(chart==2,polcoef(Q,0,x),1));
  if(!nfislocalpower(F0,pr,n/reference,2),error("Wrong center squareclass"));
  if(poldegree(R,U)>4 || poldegree(R,V)>4,error("Quartic norm degree"));
  for(i=0,4,for(j=0,4,if(i+j,
    my(c=polcoef(polcoef(R,i,U),j,V));
    if(c,margin=min(margin,nfeltval(F0,c,pr)-v))
  )));
  if(margin<=2*pr.e,error("Could not certify the full residue disk"));
  margin;
};

\\ One global residue class meets both dyadic and both odd-valuation conditions.
q_linear_lattice() = {
  my(t=Mod(Polrev(qlinear_coeffs,y),fn)/Mod(deriv(fn),fn),shift=subst(Q,x,x+t));
  my(z=polcoef(shift,0,x), primes=List(), exponents=List());
  if(denominator(nfalgtobasis(F0,t))!=1,error("Nonintegral slope center"));
  foreach([2,3,19],p,foreach(idealprimedec(F0,p),pr,
    if(p!=2 && nfeltval(F0,kapF,pr)%2==0,next);
    my(m=if(p==2,if(pr.e==8,19,4),if(p==3,2,1)),v=nfeltval(F0,z,pr));
    if(!nfislocalpower(F0,pr,kapF*z,2),error("Slope center squareclass"));
    for(j=1,4,my(c=polcoef(shift,j,x));
      if(c && nfeltval(F0,c,pr)+j*m-v<=2*nfeltval(F0,2,pr),error("Slope disk precision")));
    listput(primes,pr);listput(exponents,m);
  ));
  quartic_slope_center=t;
  quartic_slope_modulus=idealfactorback(F0,Mat([Vec(primes)~,Vec(exponents)~]));
  if(#primes!=4 || idealnorm(F0,quartic_slope_modulus)!=108297497289424896,error("Slope modulus"));
};

q_quadratic_local() = {
  my(dyadic=idealprimedec(F0,2),large=select(p->p.e==8,dyadic)[1],small=select(p->p.e==1,dyadic)[1]);
  my(digits=[0,1,phiF,1+phiF], U=varhigher("norm_disk_u",x),V=varhigher("norm_disk_v",U));
  my(c=polcoef(Q,0,x),margins=[+oo,+oo,+oo]);
  if(large.f!=2 || small.f!=2 || #Set(apply(t->nfmodpr(F0,t,large),digits))!=4,
    error("Residues of the quadratic subfield"));
  if(nfislocalpower(F0,large,c,2) || nfislocalpower(F0,large,kapF,2) || nfislocalpower(F0,large,kapF*c,2),
    error("The three dyadic squareclasses must be distinct"));
  foreach(digits,b,foreach(digits,z,margins[1]=min(margins[1],q_subfield_disk(large,1,b,z,1,U,V))));
  foreach(digits,z,margins[2]=min(margins[2],q_subfield_disk(large,0,1,z,2,U,V)));
  margins[3]=q_subfield_disk(large,0,0,1,3,U,V);
  if(margins!=[26,22,20],error("Incorrect projective disk precisions"));

  q_linear_lattice();
  print("Verified the quadratic norm identity, 21 complete subfield residue disks and a four-prime slope lattice.");
};

\\ Emit only simple degree-one residues at which all model coefficients specialize.
q_sieve_probes(count) = {
  my(den=prod(i=1,3,denominator(content(lift([s1,s2,kapF][i])))),seen=0);
  forprime(p=29,3000,if(den%p,
    foreach(polrootsmod(fn,p),r,if(seen<count && subst(deriv(fn),y,r)!=0,
      my(u=subst(lift(s1),y,r),v=subst(lift(s2),y,r),k=subst(lift(kapF),y,r));
      if(k,print("PROBE ",[p,lift(r),lift(u),lift(v),lift(k)]);seen++);
    ))
  );if(seen==count,break));
  if(seen!=count,error("Insufficient simple degree-one places"));
};
