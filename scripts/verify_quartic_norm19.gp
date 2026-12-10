\\ Load the generated quartic model and compact embedding first.
q_embed(a) = subst(lift(a), y, qbase);

q_ref_coords(a) = {
  my(p=lift(a), id=matid(54)[,1], v=0*id);
  if(p, forstep(i=poldegree(p,x),0,-1, v=qaction*v+polcoef(p,i,x)*id));
  Vec(v);
};

q_components(H) = {
  my(h=lift(Mod(H,Q)), z=varhigher("quartic_radical",x));
  my(r=Mod(z,z^6-s1*z^4+s2*z^2-1), a=2*r, b=2*r^2-s1-2/r);
  my(c=vector(4,i,polcoef(h,i-1,x)));
  \\ Reduce h modulo X^2-aX+b. Multiply its two evaluations through their sum and product.
  my(p=c[1]-b*c[3]-a*b*c[4], s=c[2]+a*c[3]+(a^2-b)*c[4]);
  my(pair=lift(p^2+a*p*s+b*s^2));
  my(u=sum(i=0,2,q_embed(polcoef(pair,2*i,z))*qunit^i));
  my(v=sum(i=0,2,q_embed(polcoef(pair,2*i+1,z))*qunit^i));
  my(n=polresultant(Q,h,x));
  if(u^2-qunit*v^2!=q_embed(n),error("Edge resultant is incompatible with the quartic norm"));
  [n,u,v];
};

q_save_point(H,path) = {
  my(c=q_components(H), t);
  if(c[1]==0 || !nfeltispower(F0,c[1]/kapF,2,&t),error("Quartic norm must equal kappa times a nonzero F-square"));
  my(w=q_embed(nfbasistoalg(F0,t)), phi=q_embed(phiF), u=c[2]-phi*w, v=2*phi*w);
  if(c[3]==0 || u^2+u*v+(3*phi-2)*v^2!=qunit*c[3]^2,error("Beta-conic output"));
  my(file=fileopen(path,"w"));
  filewrite(file,Str("{\"norm\":\"beta\",\"u\":",apply(z->Str(z),q_ref_coords(u)),",\"v\":",apply(z->Str(z),q_ref_coords(v)),"}"));
  fileclose(file);
};

q_verify() = {
  my(h=x^3-s1*x^2+s2*x-1, f=nffactor(F0,Q));
  if(matsize(f)!=[1,2] || poldegree(f[1,1])!=4 || f[1,2]!=1,error("Irreducible quartic"));
  if(!nfeltispower(F0,-19*poldisc(h),2) || nfeltispower(F0,-19,2),error("S3 cubic resolvent"));
  if(subst(fn,y,qbase)!=0 || qunit^3-q_embed(s1)*qunit^2+q_embed(s2)*qunit-1!=0,error("Cubic tower substitution"));
  if(q_embed(phiF)^2-q_embed(phiF)-1!=0 || q_ref_coords(q_embed(phiF))!=vector(54,i,i==2),error("Reference embedding for phi"));
  if(nfeltispower(F0,kapF,2),error("nonsquare kappa"));
  my(z=varhigher("quartic_variable",x), r=Mod(z,z^6-s1*z^4+s2*z^2-1));
  my(a=2*r, b=2*r^2-s1-2/r, d=2*r^2-s1+2/r);
  \\ Compare coefficients of (X^2-aX+b)(X^2+aX+d) with Q.
  if((b+d-a^2)!=-2*s1 || a*(b-d)!=-8 || b*d!=s1^2-4*s2,error("Oriented factorization"));
  my(probe=7+phiF*x+(1+Mod(y,fn))*x^2+(1+s1)*x^3);
  if(q_components(probe)[3]==0 || q_components(1)!=[1,1,0],error("Pullback identity probes"));
  print("Verified quartic S4 resolvent, relative norm one, oriented pair factorization and exact pullback.");
};

q_compact_element(h) = {
  my(a = lift(Mod(h,Q)));
  sum(i=0,3,subst(lift(polcoef(a,i,x)),y,ysabs)*ellabs^i);
};

q_relative_element(z) = lift(subst(lift(z),x,q_compact_to_relative));

q_verify_compact_field() = {
  my(original=polresultant(fn,liftall(Q),y), disc=2^120*3^32*5^36*19^58);
  quartic_abs=qabs_pol;
  if(poldegree(quartic_abs)!=72 || pollead(quartic_abs)!=1 || !polisirreducible(quartic_abs) || polsturm(quartic_abs)!=12,
    error("Compact absolute degree, irreducibility or signature"));
  if(vecsort(apply(poldegree,nfsubfields(quartic_abs,0,1)))!=[1,2,18,72],error("Quartic absolute subfields"));
  my(xi=Mod(x,quartic_abs), denominator=Mod(deriv(quartic_abs),quartic_abs));
  ellabs=Mod(qabs_quartic,quartic_abs)/denominator;
  ysabs=Mod(qabs_subfield,quartic_abs)/denominator;
  if(subst(fn,y,ysabs)!=0 || subst(original,x,ellabs)!=0,error("Compact generator substitutions"));
  my(ev(c)=subst(lift(c),y,ysabs));
  if(ellabs^4-2*ev(s1)*ellabs^2-8*ellabs+ev(s1)^2-4*ev(s2)!=0,error("Relative quartic substitution"));
  my(reverse=Mod(qabs_reverse,original)/Mod(deriv(original),original));
  if(subst(lift(reverse),x,ellabs)!=xi,error("Inverse generator"));
  q_compact_to_relative=subst(lift(reverse),x,Mod(x,Q));
  if(q_compact_element(q_relative_element(xi))!=xi,error("Relative basis conversion"));
  quartic_abs_basis=maximal_basis(quartic_abs,disc,[2,3,5,19]);
  \\ The certified Hermite basis suffices for ideal arithmetic. An archimedean LLL reduction is expensive on PARI 2.15.
  quartic_nf=nfinit([quartic_abs,quartic_abs_basis],4);
  if(quartic_nf.disc!=disc,error("Inconsistent compact field discriminant"));
  print("Verified the compact degree-72 field, its maximal order, and both generator maps.");
};

q_base_integer(coeffs) = Mod(Polrev(coeffs,y),fn)/Mod(deriv(fn),fn);

q_dyadic_checks(n,two,target,U) = {
  my(one=nfalgtobasis(n,1),ph=nfalgtobasis(n,q_embed(phiF)),digits=[one,ph,one+ph]);
  my(probes=concat([q_embed(target)],apply(q_embed,U)),bits=matrix(#two,#probes),rd=1);
  for(i=1,#two,
    my(pr=two[i],e=pr.e,modulus=idealpow(n,pr,2*e+1),bid=idealstar(n,modulus,2));
    my(b=small_unit(n,pr,modulus,qunit),m=quadratic_defect(n,pr,modulus,b,digits)[1]);
    my(c=if(m>=2*e,0,2*e+1-m),un,v=nfeltval(n,pr[2],pr,&un));
    if(v!=1 || pr.f!=2 || c!=if(e==8,4,0),error("Quadratic discriminant exponent"));
    rd*=idealnorm(n,pr)^c;
    my(t=nfeltdiv(n,un,pr[2]),ch=norm_character(n,pr,bid,b,t,one,ph));
    for(j=1,#probes,bits[i,j]=hammingweight(bitand(ch,local_word(n,pr,bid,nfalgtobasis(n,probes[j]))))%2);
  );
  if(vecmax(bits[,1]) || matrank(Mod(bits,2))!=2,error("Dyadic target or unit norm tests"));
  rd;
};

q_exact_norm_data() = {
  my(n=compactnf,two=idealprimedec(n,2));
  if(denominator(nfalgtobasis(n,qunit))!=1 || nfeltnorm(n,qunit)!=1 || vecmin(nfeltsign(n,qunit))!=1,
    error("Expected a totally positive unit"));
  foreach([3,5,19],p,foreach(idealprimedec(n,p),pr,
    if(!nfislocalpower(n,pr,qunit,2),error("Missing local linear factor at ",p))));
  my(base2=vecsort(apply(p->p.e*p.f,idealprimedec(F0,2))), above2=vecsort(apply(p->p.e*p.f,two)));
  if(base2!=[2,16] || above2!=[2,2,2,16,16,16],error("Expected split dyadic cubic"));
  halfRoot=q_base_integer(qroot_coeffs); k0=kapF/halfRoot^2;
  if(denominator(nfalgtobasis(F0,halfRoot))!=1 || denominator(nfalgtobasis(F0,k0))!=1 || nfeltnorm(F0,k0)!=-171,
    error("Normalized norm target"));
  my(prime19=q_base_integer(qprime19_coeffs),prime3=k0/prime19);
  if(denominator(nfalgtobasis(F0,prime19))!=1 || nfeltnorm(F0,prime19)!=19 ||
     denominator(nfalgtobasis(F0,prime3))!=1 || nfeltnorm(F0,prime3)!=-9,error("Base prime generators"));
  my(f=idealfactor(F0,k0));
  if(vecsort(vector(matsize(f)[1],i,[f[i,1].p,f[i,1].e,f[i,1].f,f[i,2]]))!=[[3,1,2,1],[19,3,1,1]],
    error("Incorrect base ideal"));
  my(U=apply(q_base_integer,q_unit_witnesses));
  foreach(U,u,if(denominator(nfalgtobasis(F0,u))!=1 || abs(nfeltnorm(F0,u))!=1,error("Expected a base unit")));
  my(rd=q_dyadic_checks(n,two,k0,U));
  if(rd!=2^24 || F0.disc!=2^24*3^8*5^9*19^14 || F0.sign!=[6,6] ||
     n.disc*rd*F0.disc!=2^120*3^32*5^36*19^58,error("Resolvent discriminants"));
  print("Verified the local norm conditions for k0, its absolute norm -171, and two independent unit characters.");
};

q_integral_ideals() = {
  my(n=quartic_nf, k= subst(lift(k0),y,ysabs), f=idealfactor(n,k));
  my(profile=vecsort(vector(matsize(f)[1],i,[f[i,1].p,f[i,1].e,f[i,1].f,f[i,2]])));
  if(profile!=concat(vector(4,i,[3,1,2,1]),[[19,3,1,1],[19,3,1,1],[19,6,1,2]]),
    error("Primes over the two target primes"));
  my(A=select(p->p.p==3,Vec(f[,1])),B=select(p->p.p==19,Vec(f[,1])));
  my(ideals=concat(vector(#A,i,vector(#B,j,idealmul(n,A[i],B[j])))));
  my(linear=select(p->p.e==3,B),ramified=select(p->p.e==6,B));
  quartic_parity_ideals=concat(vector(#A,i,[idealmul(n,A[i],linear[1]),idealmul(n,A[i],ramified[1])]));
  if(#Set(quartic_parity_ideals)!=8,error("Candidate parity representatives"));
  if(#Set(ideals)!=12 || Set(apply(I->idealnorm(n,I),ideals))!=[171],error("Incorrect candidates"));
  ideals;
};

q_auxiliary_ideals(I) = {
  my(n=quartic_nf,p=quartic_auxiliary_primes,out=List());
  for(i=1,3,for(j=i+1,4,listput(out,idealmul(n,I,idealmul(n,p[i],p[j])))));
  Vec(out);
};

q_split_auxiliary() = {
  my(n=quartic_nf,h=q_base_integer(qaux239_coeffs),pr=idealfactor(F0,h));
  if(denominator(nfalgtobasis(F0,h))!=1 || nfeltnorm(F0,h)!=-239 || matsize(pr)!=[1,2] ||
     nfeltval(F0,Mod(y,fn)-191,pr[1,1])<1,error("Auxiliary base prime"));
  my(f=idealfactor(n,subst(lift(h),y,ysabs)),xi=Mod(x,quartic_abs));
  if(matsize(f)!=[4,2] || Vec(f[,2])!=[1,1,1,1],error("Auxiliary prime decomposition"));
  quartic_auxiliary_primes=Vec(f[,1]);
  my(roots=[[169,32],[205,171],[211,16],[226,20]]);
  foreach(quartic_auxiliary_primes,p,
    if(p.e!=1 || p.f!=1 ||
       #select(r->nfeltval(n,xi-r[1],p)>0 && nfeltval(n,ellabs-r[2],p)>0,roots)!=1,
       error("Auxiliary root or degree")));
  my(options=q_auxiliary_ideals(quartic_ideals[1]));
  if(#Set(options)!=6 || Set(apply(I->idealnorm(n,I),options))!=[171*239^2],error("Auxiliary ideals"));
  print("Verified the generator of the split prime at 239 and its six auxiliary prime pairs.");
};

q_run() = {
  q_discriminant_identity(); q_quadratic_local();
  if(type(qquadratic)=="t_VEC",
    my(a=qquadratic[1],b=qquadratic[2]);
    if(!nfeltispower(F0,q_monic_norm(a,b)/kapF,2),error("Quadratic norm is outside the target squareclass"));
    q_save_point(x^2+a*x+b,"point.json");
  );
  q_verify();q_exact_norm_data();q_verify_compact_field();
  quartic_ideals=q_integral_ideals();
  q_split_auxiliary();
  print("Verified 12 integral norm ideals and eight marked-prime parity profiles after scalar multiplication.");
  if(type(qcandidate)=="t_POLMOD",q_save_point(q_relative_element(qcandidate),"point.json"));
  print("VERIFIED QUARTIC NORM REDUCTION");
};
iferr(q_run(),failure,print(failure);quit(1));
