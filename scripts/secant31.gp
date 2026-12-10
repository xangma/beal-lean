\\ Degree-two residual divisor in |2 S_5 - 10 R|. Finite-field pivots
\\ select minors. All kernel and multiplication identities are over Q(sqrt(5)).
secantmod(A)=subst(Mod(1,1009)*liftall(A),y,244);
secantker(A)=polekernel(A,secantmod);
secantproducts(v)=concat(vector(6,i,vector(7-i,j,v[i]*v[i+j-1])));
secantcubics(v,b)=concat(vector(6,i,apply(h->h*v[i],b)));
secantbasis(v,n)=matindexrank(secantmod(jetmatrix(v,n)))[2];

secantother(input)=
{
  my(r=Mod(y,y^2-5),forms=vector(7,k,apply(row->sum(i=1,#row,
      (row[i][2]+row[i][3]*r)*x^row[i][1]),input[k])));
  my(eq=forms[1],z=varhigher("z",y),edge=sum(j=1,#eq,polcoef(eq[j],0,x)*z^(j-1)));
  edge/=z^valuation(edge,z);
  if(poldegree(edge,z)!=1,error("Width-31 branch"));
  my(w=-polcoef(edge,0,z)/polcoef(edge,1,z)+O(x),de=vector(#eq-1,j,j*eq[j+1]),n=1);
  while(n<31,n=min(2*n,31);w=truncate(w)+O(x^n);w-=hornerw(eq,w)/hornerw(de,w));
  if(valuation(hornerw(eq,w),x)<31,error("Other cusp equation"));
  my(v=vector(6,j,hornerw(forms[j+1],w)));
  if(valuation(v,x)!=0,error("Common frame at the other cusp"));
  v;
}

secantaxis(input)=
{
  my(r=Mod(y,y^2-5),v=apply(row->Polrev(apply(c->c[1]+c[2]*r,row),x),input));
  my(f=v[1]/x^2,h=x^6);
  f/=pollead(f);
  forstep(j=5,0,-1,h+=polcoef(f-h^5,24+j)/5*x^j);
  if(f!=h^5||polcoef(h,0)==0||poldegree(gcd(h,deriv(h)*v[2]))!=0,error("Ramification divisor at zero"));
  vector(6,j,Mod(v[j+2],h^2));
}

secantaxiscoeffs(v)=matrix(12,#v,i,j,polcoef(lift(v[j]),i-1,x));
secantmultiplier(u,v,im)=
{
  my(rows=matindexrank(secantmod(im))[1],inv=vecextract(im,rows,[1..numcols(im)])^-1);
  my(all=matrix(51*#v,#u));
  for(j=1,#v,
    my(g=jetmatrix(u*v[j],51));
    g-=im*inv*vecextract(g,rows,[1..#u]);
    for(i=1,51,all[51*(j-1)+i,]=g[i,]));
  secantker(all);
}

secantquotient(v,u,n)=
{
  my(piv=Vec(secantbasis(concat(u,v),n)),sel=select(j->j>#u,piv));
  if(#piv!=#v||#sel!=2,error("Length-two restriction"));
  vecextract(v,sel-[#u,#u]);
}

verifysecant(origin,other,axis)=
{
  my(J=jetmatrix(polejets(origin),51),normal=J[1..6,]^-1,vv=seriescols(J*normal));
  my(rv=secantother(other)*normal,sv=secantaxis(axis)*normal);
  my(bl=secantproducts(vv),c2=secantbasis(bl,21),v2=vecextract(bl,c2));
  my(s2=vecextract(secantproducts(sv),c2),r2=vecextract(secantproducts(rv),c2));
  bl=secantcubics(vv,v2);
  my(c3=secantbasis(bl,31),v3=vecextract(bl,c3));
  my(s3=vecextract(secantcubics(sv,s2),c3),r3=vecextract(secantcubics(rv,r2),c3));
  if([#v2,#v3]!=[15,25],error("Canonical products"));
  my(us=secantker(secantaxiscoeffs(s2)),vr=secantker(jetmatrix(r2,10)));
  my(us3=secantker(secantaxiscoeffs(s3)),vr3=secantker(jetmatrix(r3,10)));
  if(apply(numcols,[us,vr,us3,vr3])!=[3,5,13,15],error("Divisor spaces"));
  my(b=(v2*us)[1],au=v2*vr,u3=v3*us3,vR3=v3*vr3);
  my(k=secantmultiplier(au,u3,jetmatrix(vR3*b,51)));
  if(numcols(k)!=1,error("Dimension of the residual system"));
  my(f=(au*k)[1]/b);
  if(valuation(f,x)!=0,error("Value at the width-one cusp"));
  f/=polcoef(f,0,x);
  my(nf=nfinit(y^2-5),dy=idealprimedec(nf,2)[1]);
  if(vector(13,j,idealval(nf,polcoef(f,j-1,x),dy))!=[0,2,1,0,0,0,0,1,0,0,0,0,0],error("Dyadic reduction"));
  my(u2=(v2*us)*f,q2=secantquotient(au,u2,21),im3=u3*f,q3=secantquotient(vR3,im3,31));
  my(table=jetmatrix(concat(im3,q3),31),rows=matindexrank(secantmod(table))[1]);
  my(iv=vecextract(table,rows,[1..15])^-1,maps=vector(6));
  for(j=1,6,
    my(g=jetmatrix(q2*vv[j],31),h=iv*vecextract(g,rows,[1..2]));
    if(table*h!=g,error("Multiplication on the residual divisor"));
    maps[j]=h[14..15,]);
  my(base=maps[1]^-1,coord=apply(m->base*m,maps),A=coord[2],dd=trace(A)^2-4*matdet(A),z=varhigher("z",y));
  if(!dd||#nfroots(nf,z^2+dd)!=2,error("Residue field K(i)"));
  \\ For h vanishing on O+31R, both h and s*h are sections of 4K_X.
  bl=secantcubics(vv,v3);
  my(c4=secantbasis(bl,41),v4=vecextract(bl,c4),r4=vecextract(secantcubics(rv,r3),c4));
  my(d=secantker(matconcat([jetmatrix(v4,1);jetmatrix(r4,31)]))[,1],g=(v4*d)/x);
  my(J4=jetmatrix(v4,41),pr=matindexrank(secantmod(J4))[1],gjet=jetmatrix([g],41));
  my(e=matsolve(vecextract(J4,pr,[1..35]),vecextract(gjet,pr,[1]))[,1]);
  if(J4*e!=gjet[,1],error("Multiplication by the base parameter"));
  my(e2=vecextract(secantproducts(coord),c2),e3=vecextract(secantcubics(coord,e2),c3));
  my(e4=vecextract(secantcubics(coord,e3),c4),sm=(e4*d)^-1*(e4*e),r=Mod(y,y^2-5));
  if(375*trace(sm)!=1145+141*r||375*matdet(sm)!=945+216*r,error("Quadratic parameter"));
  1;
}
