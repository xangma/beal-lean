\\ Exact Khuri–Makdisi group-law checks over the finite field using stock PARI/GP.
numcols(m)=matsize(m)[2];
coordinate(m,v)=matrix(matsize(m)[1],numcols(m),i,j,m[i,j]*v[i]);
productspan(a,b)=matimage(matconcat(vector(numcols(a),j,coordinate(b,a[,j]))));
subspace(v,a,b)=
{
  my(h=matker(b~)~, constraints);
  constraints=matconcat(vector(numcols(a),j,coordinate(h~,a[,j])~*v)~);
  v*matker(constraints);
}
chord(a,b,v)=
{
  my(ab=productspan(a,b), c);
  if(numcols(ab)!=21,error("Wrong product dimension"));
  c=subspace(v[3],v[1],ab);
  if(numcols(c)!=8,error("Wrong difference dimension"));
  subspace(v[2],c,coordinate(v[2],c[,1]));
}
classzero(w,v)=(numcols(subspace(v[1],v[1],w))==1);
classequal(a,b,v)=(numcols(subspace(v[2],a,coordinate(b,a[,1])))==1);
fieldmatrix(rows,g)=matrix(#rows,#rows[1],i,j,subst(Polrev(rows[i][j],t),t,g));
frobmatrix(a,cycle)=
{
  my(v=matrix(matsize(a)[1],numcols(a)));
  for(i=1,#cycle,for(j=1,numcols(a),v[cycle[i],j]=a[i,j]^19));
  v;
}
verifyorbit(defpoly,cycle,vone,rawpoint)=
{
  my(g=ffgen(Mod(1,19)*Polrev(defpoly,x),'a),v=vector(3),w,f2,f5,square,principal);
  v[1]=fieldmatrix(vone,g);
  v[2]=productspan(v[1],v[1]);
  v[3]=productspan(v[1],v[2]);
  if(apply(numcols,v)!=[8,21,34],error("Incorrect evaluation dimensions"));
  w=fieldmatrix(rawpoint,g);
  if(matsize(w)!=[66,8] || matrank(w)!=8 || matrank(concat(v[2],w))!=21,error("Invalid subspace"));
  square=productspan(w,w);
  principal=subspace(v[2],v[2],square);
  if(numcols(square)!=21 || numcols(principal)!=1 || matrank(coordinate(v[2],principal[,1]))!=21, error("Failed square identity"));
  if(classzero(w,v),error("Trivial divisor class"));
  f2=frobmatrix(frobmatrix(w,cycle),cycle);
  f5=frobmatrix(frobmatrix(frobmatrix(f2,cycle),cycle),cycle);
  if(!classequal(chord(w,f2,v),f5,v),error("Frobenius relation failed"));
  1;
}
