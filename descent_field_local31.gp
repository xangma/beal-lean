\\ Factor the primitive absolute polynomial over the four required completions.
\\ Row entries are (ramification index, residue degree, field discriminant exponent).
localfieldrows(P,p,scale)=
{
  my(g=subst(P,x,scale*x));g/=content(g);
  my(F=factorpadic(g,p,160),out=vector(matsize(F)[1]));
  for(i=1,#out,
    my(f=F[i,1],h=liftall(f),n=poldegree(h),prec=padicprec(f,p));
    if(F[i,2]!=1||pollead(h)!=1||n*prec<=2*valuation(poldisc(h),p),
       error("Insufficient local factor precision"));
    my(nf=nfinit([h,[p]]),pr=idealprimedec(nf,p));
    if(#pr!=1||pr[1].e*pr[1].f!=n,error("Local factor degree"));
    out[i]=[pr[1].e,pr[1].f,valuation(nf.disc,p)];
  );
  if(vecsum(apply(v->v[1]*v[2],out))!=124,error("Local decomposition degree"));
  out;
}
verifylocalfield(P)=
{
  my(primes=[2,3,5,31],scale=[2,1/27,1/125,1]);
  my(types=[[[1,2,0],[1,4,0],[1,6,0],[1,12,0],[2,4,8],[2,6,12],[2,12,24],[8,2,28]],
            [[1,2,0],[1,4,0],[1,8,0],[2,4,4],[2,8,8]],
            [[2,1,1],[2,2,2],[2,4,4],[2,8,8]],
            [[2,1,1],[2,3,3],[6,1,5],[6,3,15],[10,1,9]]]);
  my(counts=[[4,1,2,1,1,2,1,2],[6,8,2,4,2],[2,2,6,4],[2,2,2,2,6]],disc=vector(4));
  if(poldegree(P)!=124||poldegree(gcd(Mod(1,19)*P,Mod(1,19)*deriv(P)))!=0,
     error("Absolute conjugate polynomials repeat"));
  for(i=1,4,
     my(a=localfieldrows(P,primes[i],scale[i]),s=Set(a));
     if(s!=types[i]||apply(v->#select(u->u==v,a),s)!=counts[i],error("Local decomposition"));
     disc[i]=vecsum(apply(v->v[3],a)));
  if(disc!=[112,32,62,102],error("Absolute discriminant exponents"));
  1;
}
