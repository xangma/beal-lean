\\ Direct abscissa checks on both rational gap points and all their images.
check_maps(X,Y,T,S) = {
  my(H=X+Y,g=X-Y,N=core(X*Y*H*g),z=S/T,xq=-N*z);
  my(y2=xq*(xq-N)*(xq+N));
  if(!issquare(y2), error("not a rational gap point"));
  for(k=1,3,
    my(d=[0,-N,N][k], u=xq-d, a=3*d, b=3*d^2-N^2, xp=y2/u^2);
    my(pred=[(1-z^2)/z,z*(1+z)/(1-z),z*(1-z)/(1+z)][k]);
    if(xp!=N*pred || xp!=u+a+b/u, error("wrong abscissa"));
    my(yp2=y2*(1-b/u^2)^2);
    if(yp2!=xp*(xp^2-2*a*xp+a^2-4*b), error("wrong quotient"));
    if(valuation(xp,5)!=1-valuation(T,5), error("reduced pole depth"));
  );
};
check_maps(125,8,125,8);
check_maps(117,8,125,109);

\\ Check all primes over 3 (both inert) and 5 (one split row, one inert).
check_degree(T,S,prime) = {
  my(a2=[T^2-S^2,S*(T+S)/2]);
  for(k=1,2,
    my(d=core(4*a2[k]), K=nfinit(x^2-d), a=Mod(x,K.pol)*sqrtint(4*a2[k]/d)/2);
    my(places=idealprimedec(K,prime), c=[-1,1/2][k], M=[S,T-S][k]);
    my(f=if(kronecker([-1,2][k],prime)==1,1,2));
    if(a^2!=a2[k] || #places*f!=2, error("root field or splitting"));
    for(i=1,#places, forstep(sign=-1,1,2,
      my(h=sign*a-T, d0=c*M^2, F=ellinit([0,-h,0,-d0,h*d0],K));
      if(places[i].e!=1 || places[i].f!=f || nfeltval(K,F.c4,places[i])!=0 ||
         nfeltval(K,F.disc,places[i])!=2*valuation(T,prime),
         error("depth or residual degree at target"));
    ));
  );
};
check_degree(3^5,8,3);
check_degree(3^5,3^5-16,3);
check_degree(5^3,8,5);
check_degree(5^3,5^3-16,5);
print("Both kernels and placements: inert target 3, split/inert target 5");

\\ Choose roots in the whole unit group modulo a prime power.
proot(value, prime, depth, e) = {
  my(modulus=prime^depth,order=eulerphi(modulus));
  if(gcd(e,order)!=1 || value%prime==0, error("root not unique"));
  return(Mod(value,modulus)^lift(Mod(e,order)^(-1)));
};

\\ Compute the actual j and c4 valuations at both embeddings of a split place.
\\ Aligned signs use the primitive local model, dividing root differences by gcd.
check_place(a2,T,M,c,prime,kind,depth) = {
  my(rad=sqrt(a2+O(prime^(4*depth+24))), js=List());
  forstep(sign=-1,1,2,
    my(h=sign*rad-T,k=min(valuation(h,prime),valuation(M,prime)));
    my(h0=h/prime^k, d0=c*(M/prime^k)^2);
    my(F=ellinit([0,-h0,0,-d0,h0*d0]));
    my(j0=64*(h0^2+3*d0)^3/(d0*(h0^2-d0)^2), v=valuation(F.j,prime));
    if(v>=padicprec(F.j,prime) || valuation(F.j-j0,prime)<=v, error("uncertified j valuation"));
    if(v<0 && (valuation(F.c4,prime)!=0 || valuation(F.disc,prime)!=-v),
       error("nonminimal multiplicative model"));
    if(v>=0 && valuation(F.disc,prime)!=0, error("bad aligned model"));
    listput(js,v);
  );
  my(vs=vecsort(Vec(js)));
  if(vs[1]!=-2*depth || if(kind=="target",vs[2]!=vs[1],vs[2]<0),
     error("wrong depths: ",vs));
  return(vs);
};

check_control(height_target,even_term) = {
  my(q=17,e=19,s=23,r=29,py=7,pg=13,Y=(if(even_term==2,2,1)*py)^(2*s));
  my(two=if(even_term==1,Mod(2,4),if(even_term==2,Mod(1,4),
      proot(2^r+(2*height_target-1)*Y,2,r+1,e))));
  my(x=lift(chinese([two,Mod(q,q^2),Mod(1,py),
       proot((1+height_target)*Y+pg^2,pg,3,e),
       proot(if(height_target,Y+11,11-Y),11,2,e)])));
  my(T=x^e, X=if(height_target,T-Y,T),H=X+Y,g=X-Y);
  if(g<=0 || gcd(X,Y)!=1 || valuation(T,q)!=e || (even_term==1 && valuation(T,2)!=e) ||
     valuation(g,pg)!=2 || valuation(if(height_target,X,H),11)!=1,
     error("input powers, primitivity or valuations"));
  my(other=if(height_target,X,H));
  if(valuation(other,2)!=if(even_term==3,r,0) || valuation(Y,2)!=if(even_term==2,2*s,0),
     error("dyadic placement"));
  for(i=1,4,
    my(ell=[2,q,py,pg][i], depth=valuation(other,ell),unit=other/ell^depth);
    if(depth%r || proot(unit,ell,2*s+1,r)^r!=Mod(unit,ell^(2*s+1)),
       error("third local root"));
  );
  my(S=if(height_target,g,Y),a2=[T^2-S^2,S*(T+S)/2]);
  if(issquare(a2[1]) || issquare(a2[2]), error("expected two quadratic fields"));
  for(k=1,2,
    my(M=[S,T-S][k],c=[-1,1/2][k], ell=if(M%py==0,py,pg));
    my(vs=check_place(a2[k],T,M,c,q,"target",e));
    my(ws=check_place(a2[k],T,M,c,ell,"second",valuation(M,ell)));
    print("T=",if(height_target,"H","X"),", even=",["T","Y","other"][even_term],", kernel=",["0","-N"][k],
          ": v_17(j)=",vs,", v_",ell,"(j)=",ws);
  );
};
for(j=0,1, for(pos=1,3,check_control(j,pos)));
