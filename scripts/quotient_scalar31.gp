\\ Linear algebra over the unramified ring (Z/19^4)[t]/T.
\\ All image and kernel calculations certify that their chosen unit minor lifts the full rank.
localfield(v)=Mod(Mod(1,localmod)*Polrev(v,t),localT);
residue(q)=subst(liftall(q),t,localgen);
liftresidue(q)=Mod(Mod(1,localmod)*subst(liftall(q.pol),'a,t),localT);
localmatrix(rows)=matrix(#rows,#rows[1],i,j,localfield(rows[i][j]));
localinverse(a)=
{
  my(c=apply(liftresidue,apply(residue,a)^(-1)));
  for(k=1,2,c=c*(2*matid(numcols(a))-a*c));
  if(a*c!=matid(numcols(a)),error("Failed unit-block inversion"));
  c;
}
localimage(a)=
{
  my(v=matindexrank(apply(residue,a)),r=vecextract(a,[1..matsize(a)[1]],v[2]));
  my(c=localinverse(vecextract(a,v[1],v[2]))*vecextract(a,v[1],[1..numcols(a)]));
  if(r*c!=a,error("Nonfree image"));
  r;
}
localkernel(a)=
{
  my(v=matindexrank(apply(residue,a)),n=numcols(a),r=#v[1],free=setminus([1..n],Set(Vec(v[2]))));
  my(c=-(localinverse(vecextract(a,v[1],v[2]))*vecextract(a,v[1],free)),k=matrix(n,#free));
  for(i=1,r,for(j=1,#free,k[v[2][i],j]=c[i,j]));
  for(j=1,#free,k[free[j],j]=1);
  if(a*k!=matrix(matsize(a)[1],#free),error("Nonfree kernel"));
  k;
}
localproduct(a,b)=localimage(matconcat(vector(numcols(a),j,coordinate(b,a[,j]))));
localsub(v,a,b)=
{
  my(h=localkernel(b~)~,c=matconcat(vector(numcols(a),j,coordinate(h~,a[,j])~*v)~));
  v*localkernel(c);
}
checklocaltors(w,v)=
{
  my(square=localproduct(w,w),a=localsub(v,v,square));
  if(numcols(square)!=21||numcols(a)!=1||matrank(apply(residue,coordinate(v,a[,1])))!=21,
     error("Failed two-torsion square identity"));
}
chartvalue(w,v,u,rows,inv)=
{
  my(a=localsub(v,v,localproduct(w,u[1])),c,line,coordinates);
  if(numcols(a)!=1,error("First chart line"));
  c=localsub(v,w,coordinate(v,a[,1]));
  if(numcols(c)!=8,error("Degree-six effective divisor"));
  line=localsub(v,v,localproduct(c,u[2]));
  if(numcols(line)!=1,error("Second chart line"));
  coordinates=inv*vecextract(line,rows,[1]);
  if(residue(coordinates[1,1])==0,error("Ratio denominator"));
  my(u=coordinates[1,1],uiv=liftresidue(residue(u)^(-1)));
  for(k=1,2,uiv=uiv*(2-u*uiv));
  if(u*uiv!=1,error("Nonunit chart coordinate"));
  coordinates[2,1]*uiv;
}
finiteadd(a,b,v)=
{
  my(n=chord(a,b,v));
  subspace(v[2],n,coordinate(v[2],n[,1]));
}
finitemul(w,n,v)=
{
  my(bits=binary(n),r=w);
  for(i=2,#bits,r=finiteadd(r,r,v);if(bits[i],r=finiteadd(r,w,v)));
  r;
}
signeddivisor(v,conditions)=
{
  my(win=v[1]*Mat(apply(Col,conditions[1])), f=v[1]*Col(conditions[2]));
  my(atu=v[2]*Mat(apply(Col,conditions[3])), residual, both);
  residual=subspace(v[2],win,coordinate(v[2],f));
  if(numcols(residual)!=10,error("Residual divisor of section through 2O"));
  both=matker(concat(residual,-atu));
  if(numcols(both)!=8,error("Intersection with vanishing at U5"));
  residual*vecextract(both,[1..10],[1..8]);
}
verifyquotient(defpoly,pival,cycle,vone,vbasis,imgcoords,chartcoeff,uconditions,oldpoint,expected)=
{
  my(v=vector(3),u,w,rows,inv,forms,z,orbit,coefficients,rsign,reference);
  localmod=19^4; localT=Mod(1,localmod)*Polrev(defpoly,t);
  localgen=ffgen(Mod(1,19)*Polrev(defpoly,t),'a);
  my(pi=localfield(pival),g=localfield([0,1]));
  if(subst(Polrev(defpoly,x),x,pi)!=0||residue(pi)!=residue(g)^19,error("Invalid lifted Frobenius"));
  v[1]=localmatrix(vone);
  v[2]=matrix(66,21,i,j,v[1][i,vbasis[j][1]+1]*v[1][i,vbasis[j][2]+1]);
  my(v0=vector(3));v0[1]=apply(residue,v[1]);v0[2]=apply(residue,v[2]);v0[3]=productspan(v0[1],v0[2]);
  if(apply(matrank,v0)!=[8,21,34],error("Degree-13 RR spaces"));
  w=apply(q->v[2]*localmatrix(q),imgcoords);
  reference=fieldmatrix(oldpoint,localgen);
  if(!classequal(reference,apply(residue,w[1]),v0),error("Wrong Singer class reduction"));
  rsign=finitemul(signeddivisor(v0,uconditions),6806583,v0);
  if(classzero(rsign,v0)||!classzero(chord(rsign,rsign,v0),v0),error("Bad sign two-torsion"));
  if(!classequal(chord(reference,rsign,v0),apply(residue,w[2]),v0),error("Wrong sign translate"));
  u=apply(c->v[2]*matrix(21,14,i,j,c[i][j]),chartcoeff);
  rows=matindexrank(v0[2])[1];inv=localinverse(vecextract(v[2],rows,[1..21]));
  for(k=1,2,checklocaltors(w[k],v[2]));
  z=chartvalue(w[1],v[2],u,rows,inv)+chartvalue(w[2],v[2],u,rows,inv);
  if(residue(z)^19==residue(z),error("Nonseparating quotient scalar"));
  orbit=vector(31);for(i=1,31,orbit[i]=z;z=subst(liftall(z),t,pi));
  if(z!=orbit[1],error("Frobenius orbit"));
  coefficients=Vec(prod(i=1,31,x-orbit[i]));
  if(coefficients!=Vecrev(expected),error("Wrong quotient orbit polynomial"));
  1;
}
