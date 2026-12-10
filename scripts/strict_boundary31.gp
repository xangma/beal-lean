\\ Two traces of lifted covectors at each place above 3.
\\ The unramified absolute degree-eight field has generator u, and pi^2=3.
strictparts(a)=if(type(a)=="t_POLMOD"&&variable(a.mod)==y,[polcoef(lift(a),0,y),polcoef(lift(a),1,y)],[a,0]);
strictuv(a)=min(10000,valuation(if(type(a)=="t_POLMOD",lift(a),a),3));
strictval(a)=my(c=strictparts(a));min(2*strictuv(c[1]),1+2*strictuv(c[2]));
strictrep(a)=if(type(a)=="t_POLMOD",Mod(truncate(lift(a)),T3),truncate(a));
strictroot(f,b)=
{
  my(df=deriv(f),v=strictval(subst(df,x,b)),h=strictval(subst(f,x,b)));
  if(h<=2*v,error("3-adic Hensel seed"));
  b+=O(3^240);
  for(i=1,11,b-=subst(f,x,b)/subst(df,x,b));
  my(c=strictparts(b));b=strictrep(c[1])+pi3*strictrep(c[2]);
  h=strictval(subst(f,x,b));
  if(h<=2*v||h-v<100,error("3-adic root precision"));
  b+(1+pi3)*sum(i=0,7,U3^i)*O(3^min(240,(h-v)\2-2));
}
strictconj(a)=my(c=strictparts(a));c[1]-pi3*c[2];
strictfrob(a)=my(c=strictparts(a));strictunfrob(c[1])+pi3*strictunfrob(c[2]);
strictunfrob(a)=if(type(a)=="t_POLMOD",subst(lift(a),t,F3),a);
strictfieldlift(a)=subst(liftall(a.pol),variable(a.pol),U3);
strictseed(v)=subst(Polrev(v,t),t,U3);
strictsqrt(u)=
{
  my(v=strictval(u));if(v%2,error("Odd valuation of lifted-pair discriminant"));
  my(unit=u/pi3^v,c=strictparts(unit)[1]);
  if(type(c)=="t_POLMOD",c=lift(c));
  my(h=subst(Mod(1,3)*liftall(truncate(c)),t,j3)*j3^0);
  strictroot(x^2-unit,strictfieldlift(sqrt(h)))*pi3^(v/2);
}
strictpair(z,polys,dens,der)=
{
  my(q=vector(11,i,subst(polys[i],x,z)/(dens[i]*subst(der,x,z))));
  my(root=strictsqrt(z^2-4*q[11]),a=(z+root)/2,b=z-a);
  [concat(vector(5,i,(a*q[i]-q[5+i])/root),[a,1]),
   concat(vector(5,i,(q[5+i]-b*q[i])/root),[b,1])];
}

\\ If three lifted classes sum to zero, their product has a monic
\\ square root in L(18O). Its principal part must pass all six gap tests.
strictgap(product,basis)=
{
  my(a=vector(18));a[1]=1;product*=x^36;
  for(n=1,17,a[n+1]=(polcoef(product,n)-sum(i=1,n-1,a[i+1]*a[n-i+1]))/2);
  my(h=Polrev(a,x)/x^18+O(x^0));
  forstep(n=18,7,-1,h-=polcoef(h,-n)*basis[n-6]);
  my(vals=vector(6,i,polcoef(h,-i)));
  if(vecmin(apply(c->padicprec(liftallprecision(c),3),vals))<20,error("Precision at the cusp gaps"));
  vecmin(apply(strictval,vals));
}
liftallprecision(c)=apply(a->if(type(a)=="t_POLMOD",lift(a),a),strictparts(c));
strictlinear(c,fs)=sum(i=1,7,c[i]*fs[i]);

strictside(field,groups,fs,r,d,seeds)=
{
  my(co=v->v[1]+v[2]*r+d*(v[3]+v[4]*r));
  my(lead=co(field[1]),P=Pol(concat([lead],apply(co,field[2]))),G=subst(P,x,x/27));
  G/=pollead(G);
  my(bs=vector(5,i,strictseed(seeds[i])+if(i==5,pi3*strictseed(seeds[6]),0)));
  my(ts=apply(b->strictroot(G,b),bs));
  if(vecmax(apply(b->strictval(subst(deriv(G),x,b)),bs))>2,error("Root separation threshold"));
  for(i=1,5,for(j=1,i-1,if(strictval(ts[i]-ts[j])>2,error("Coincident covectors"))));
  for(i=1,4,if(strictval(strictconj(ts[i])-ts[i])<=2,error("Ramified unramified-orbit seed")));
  for(i=1,3,if(strictval(strictfrob(ts[i])-ts[i])<=2,error("Nonrational covector")));
  if(strictval(strictfrob(ts[4])-ts[4])>2||strictval(strictfrob(strictfrob(ts[4]))-ts[4])<=2,
     error("Unramified quadratic orbit"));
  if(strictval(strictconj(ts[5])-ts[5])>2,error("Trivial inertia orbit"));
  my(polys=apply(c->Pol(apply(co,c[2]))*lead,groups),dens=apply(c->co(c[1]),groups));
  my(pairs=apply(z->strictpair(z/27,polys,dens,deriv(P)),ts));
  my(fixed=apply(c->strictlinear(c,fs),concat(pairs[1..3])));
  my(basis=concat(fs[2..8],vector(5,i,fs[2]*fs[1+i])),matched=vector(2));
  for(j=1,2,
    my(c=pairs[3+j][1],other=if(j==1,apply(strictfrob,c),apply(strictconj,c)));
    my(product=strictlinear(c,fs)*strictlinear(other,fs));
    my(gaps=apply(h->strictgap(product*h,basis),fixed));
    matched[j]=select(i->gaps[i]>=0,[1..6]);
    if(#matched[j]!=1||vecmax(gaps)<40,error("Rational trace not identified")));
  if(matched[1]!=matched[2],error("The two traces differ by rational two-torsion"));
  1;
}

strictboundary(field,groups,jets)=
{
  local(T3=t^8+t^7+2*t^6+t^3+2*t^2+2*t+1);
  if(!polisirreducible(Mod(1,3)*T3),error("Unramified field"));
  local(U3=Mod(t,T3),j3=ffgen(Mod(1,3)*T3,'j),pi3=Mod(y,y^2-3));
  local(F3=strictparts(strictroot(subst(T3,t,x),strictfieldlift(j3^9)))[1]);
  my(chi=strictseed([0,2,0,2,0,0,2,2]),r=strictparts(strictroot(x^2-5,chi))[1]);
  my(d=strictparts(strictroot(x^2+31,chi))[1]);
  my(at3=a->subst(liftall(a),y,r),fs=vector(8,i,sum(n=-13,21,at3(polcoef(jets[i],n))*x^n)+O(x^22)));
  my(seeds=[
    [[157,36,189,36,81,162,63,171],[142,159,126,240,216,108,96,6],[76,172,66,145,90,207,58,34],
     [218,136,121,188,74,154,90,147],[130,95,77,151,1,50,26,234],[97,236,239,57,162,139,173,170]],
    [[231,141,153,222,54,27,186,42],[216,224,69,8,72,117,149,146],[223,148,102,40,117,99,16,1],
     [234,112,105,187,123,111,220,232],[110,46,11,165,52,6,108,144],[122,232,136,188,15,98,152,149]]
  ]);
  for(i=1,2,strictside(field,groups,fs,r,(-1)^i*d,seeds[i]));
  1;
}
