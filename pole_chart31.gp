\\ The variable x denotes the local parameter in jets and f_7 in the norm.
pole19(z)=Mod(1,19)*subst(liftall(z),y,9);
jetmatrix(v,n)=matrix(n,#v,i,j,polcoef(v[j],i-1));
seriescols(M)=vector(numcols(M),j,Polrev(Vec(M[,j]),x)+O(x^matsize(M)[1]));
hornerw(v,w)=my(a=0);forstep(i=#v,1,-1,a=a*w+v[i]);a;
polejets(input)=
{
  my(r=Mod(y,y^2-5),forms=vector(7,k,apply(row->sum(i=1,#row,
        (row[i][2]+row[i][3]*r)*x^row[i][1]),input[k])));
  my(eq=forms[1],de=vector(32,j,j*eq[j+1]),w=-polcoef(eq[32],0)/polcoef(eq[33],0),n=1);
  if(w==0||subst(hornerw(de,w),x,0)==0,error("Width-one cusp root"));
  w+=O(x);
  while(n<61,n=min(2*n,61);w=truncate(w)+O(x^n);w-=hornerw(eq,w)/hornerw(de,w));
  if(valuation(hornerw(eq,w),x)<61,error("Cusp equation"));
  vector(6,j,hornerw(forms[j+1],w));
}
independentjets(v,n)=vecextract(v,matindexrank(pole19(jetmatrix(v,n)))[2]);
polekernel(A,{reduce=pole19})=
{
  my(minor=matindexrank(reduce(A)),rows=minor[1],piv=minor[2],n=numcols(A));
  my(free=setminus([1..n],Set(Vec(piv))),K=matrix(n,#free));
  my(C=-matsolve(vecextract(A,rows,piv),vecextract(A,rows,free)));
  for(i=1,#piv,for(j=1,#free,K[piv[i],j]=C[i,j]));
  for(j=1,#free,K[free[j],j]=1);
  if(A*K!=matrix(matsize(A)[1],#free),error("Kernel fails in characteristic zero"));
  K;
}
polefunctions(raw)=
{
  my(J=jetmatrix(raw,61),V=seriescols(J*J[1..6,]^-1));
  my(V2=independentjets(concat(vector(6,i,vector(7-i,j,V[i]*V[i+j-1]))),21));
  my(V3=independentjets(concat(vector(6,i,apply(s->s*V[i],V2))),31));
  if(#V2!=15||#V3!=25,error("Pluricanonical dimensions"));
  my(g=(V2*polekernel(jetmatrix(V2,13)))[1],hs=V3*polekernel(jetmatrix(V3,13)));
  my(h=sum(i=1,#hs,i*hs[i]));
  if(valuation(g,x)!=13||valuation(h,x)!=13,error("Sections at O"));
  my(A=jetmatrix(concat(apply(s->s*h,V2),apply(s->-s*g,V3)),51),K=polekernel(A));
  if(numcols(K)!=8,error("Intersection dimension"));
  my(v=V2*vecextract(K,[1..15],[1..8])/g,orders=concat([0],[7..13]));
  my(f=v*matrix(8,8,i,j,polcoef(v[j],-orders[i]))^-1);
  if(apply(s->valuation(s,x),f)!=-orders,error("Pole orders"));
  f;
}
poleproducts(f)=
{
  my(orders=concat([0],[7..26]),base=vector(21),ms=vector(7,i,matrix(7,7)));
  for(i=1,21,my(n=orders[i],r=n%7);
    base[i]=if(r==0,f[2]^(n\7),f[r+2]*f[2]^(n\7-1)));
  ms[1]=matid(7);
  for(i=2,7,ms[i][i,1]=1);
  for(i=2,7,for(j=i,7,
    my(v=f[i+1]*f[j+1],col=vector(7),n,r,c);
    forstep(k=21,1,-1,n=orders[k];r=n%7;c=polcoef(v,-n);v-=c*base[k];
      col[1+r]+=c*x^(n\7-(r!=0)));
    if(valuation(v,x)<=0,error("Residual principal part"));
    ms[i][,j]=ms[j][,i]=Col(col)));
  ms;
}
polematrix(ms,c)=ms[6]+(c[1]+x*c[2])*ms[1]+sum(j=3,6,c[j]*ms[j-1]);
monicsqrt(N)=
{
  if(poldegree(N)!=12||pollead(N)!=1,error("Norm degree or leading coefficient"));
  my(h=x^6);forstep(i=5,0,-1,h+=polcoef(N-h^2,6+i)/2*x^i);h;
}
polelocal(ms,c)=
{
  my(M=polematrix(ms,c),N=matdet(M),h=monicsqrt(N));
  if(N!=h^2||poldegree(gcd(h,deriv(h)))!=0,error("Residual norm or support"));
  my(a=matadjoint(M),dirs=concat([ms[1],x*ms[1]],ms[2..5]));
  my(J=matrix(6,6,i,j,polcoef(trace(a*dirs[j])%h,i-1)));
  if(matdet(J)==0,error("Singular residual system"));
  [h,matdet(J)];
}
signedcoefficients()=
{
  my(triples=[
    [2967248044908347123456325531583809724498296511622950511823536586266376546739516629293, -642985607500690046062291199354100937289101446155336925139280561040867102932876872587, 44724582448936731536613126982379096645258999019240246714018735485333046616986393928527832031250],
    [-2827739959293440718359783226757783043351465907811016769532686110802814475, 152880701582182682406153906326903861172260305991480002920084132072331739, 311341753262839145195064541191222471927768927802547570614117972412109375],
    [4584037634908109700596352040392666698829299694717251200426897889734350, -187565904597080634987625363806394025347407679252685390543896194791033, 276748225122523684617835147725531086158016824713375618323660419921875],
    [-23765440118526799047027660282448872027150813327327293960550240979565, 692420960311418496654364047774131679451971811656618132264503339079, 1229992111655660820523711767669027049591185887615002748105157421875],
    [1695450129276200746713675287043337456226303822423465985783838037, -31364702569588636397917403849870839753000249748180768690378576, 121480702385744278570243137547558227120117124702716320800509375],
    [-80929300950153886604190958936120, 714928223296509939875946768374, 14229119344132784299214120929875]
  ]);
  apply(v->(v[1]+v[2]*Mod(y,y^2-5))/v[3],triples);
}
checksigned(ms)=
{
  my(c=signedcoefficients(),M=polematrix(ms,c),V=matrix(13,13,i,j,(i-1)^(j-1)));
  my(N=Polrev(Vec(matsolve(V,vector(13,i,matdet(subst(M,x,i-1)))~)),x),h=monicsqrt(N));
  if(N!=h^2,error("Norm is not an exact square over K"));
  my(r=polelocal(pole19(ms),pole19(c)));
  if(pole19(h)!=r[1]||liftall(r[1])!=x^6+12*x^5+12*x^4+7*x^3+10*x^2+x+13||r[2]!=Mod(9,19),
     error("Wrong signed fibre"));
}
orbitcoefficients(w,v2,res,j2,bjet)=
{
  my(f=subspace(v2,v2,productspan(w,w)),both=matker(concat(w,-res)));
  if(numcols(f)!=1||numcols(both)!=1,error("Divisor sections"));
  my(g=w*vecextract(both,[1..8],[1]),rows=matindexrank(v2)[1]);
  my(inv=vecextract(v2,rows,[1..21])^-1);
  my(fj=j2*inv*vecextract(f,rows,[1])[,1],gj=j2*inv*vecextract(g,rows,[1])[,1]);
  my(z=gj^2/(fj*bjet^2));
  if(valuation(z,x)!=-12,error("Effective divisor meets the cusp"));
  z/=polcoef(z,-12);
  apply(j->polcoef(z,j),[0,-7,-8,-9,-10,-11]);
}
halfconstraints(M,h,B)=
{
  my(A=matadjoint(M)*B);
  matrix(42,13,i,j,polcoef(A[(i-1)\6+1,j]%h,(i-1)%6));
}
checktranslate(ms,c,d)=
{
  my(T=polematrix(ms,pole19(signedcoefficients())),P=polematrix(ms,c),Q=polematrix(ms,d));
  my(hT=monicsqrt(matdet(T)),hP=monicsqrt(matdet(P)),orders=concat([0],[7..18]));
  if(poldegree(gcd(hT,hP))!=0,error("Half-divisors meet over the x-line"));
  my(B=matrix(7,13,i,j,my(n=orders[j],r=n%7);if(i==r+1,x^(n\7-(r!=0)),0)));
  my(A=matconcat([halfconstraints(T,hT,B);halfconstraints(P,hP,B)]),ker=matker(A));
  if(numcols(ker)!=1||ker[13,1]==0,error("Translation interpolation"));
  my(a=B*ker[,1]/ker[13,1],g=sum(j=1,7,a[j]*ms[j]));
  if(g^2!=T*P*Q,error("Translation identity"));
}
checkorbit(ms,raw,data)=
{
  my(gen=ffgen(Mod(1,19)*Polrev(data[1],t),'a),v1=fieldmatrix(data[2],gen));
  my(pairs=data[3],v2=matrix(66,21,i,j,v1[i,pairs[j][1]+1]*v1[i,pairs[j][2]+1]));
  my(v3=productspan(v1,v2),q=data[4],quad=vector(15,i,raw[q[i][1]+1]*raw[q[i][2]+1]));
  my(j1=pole19(quad)*Mat(apply(Col,data[5]))/x^7,j2=vector(21,i,j1[pairs[i][1]+1]*j1[pairs[i][2]+1]));
  my(basis=matker(jetmatrix(j1,6)),b=sum(i=1,numcols(basis),i*basis[,i]),bjet=j1*b);
  if(valuation(bjet,x)!=6,error("Auxiliary section at O"));
  my(res=subspace(v2,v2*matker(jetmatrix(j2,6)),coordinate(v3,v1*b)));
  my(points=apply(u->v2*fieldmatrix(u,gen),data[6]));
  my(v=[v1,v2,v3],f2=frobmatrix(frobmatrix(points[1],data[7]),data[7]),f5=f2);
  for(i=1,3,f5=frobmatrix(f5,data[7]));
  if(!classequal(chord(points[1],f2,v),f5,v),error("Wrong Frobenius summand"));
  my(c=apply(P->orbitcoefficients(P,v2,res,j2,bjet),points));
  for(k=1,2,polelocal(ms,c[k]));
  checktranslate(ms,c[1],c[2]);
  if(poldegree(gcd(monicsqrt(matdet(polematrix(ms,c[1]))),
                   monicsqrt(matdet(polematrix(ms,c[2])))))!=0,error("Intersecting zero fibres"));
  my(z=c[1][6]+c[2][6]);if(poldegree(minpoly(z))!=31,error("Quotient coordinate degree"));
  apply(u->apply(cj->liftall(Vecrev(cj.pol,31)),u),c);
}
poletriple(z)=my(v=lift(z),a=polcoef(v,0,y),b=polcoef(v,1,y),d=lcm(denominator(a),denominator(b)));[a*d,b*d,d];
polerows(A)=vector(matsize(A)[1],i,apply(poletriple,Vec(A[i,])));
verifypolechart(input,data,exporttables=0)=
{
  my(raw=polejets(input),f=polefunctions(raw),ms=poleproducts(f));
  checksigned(ms);
  my(seed=checkorbit(pole19(ms),raw,data));
  if(exporttables,
     my(T=polematrix(ms,signedcoefficients()));
     return([vector(6,i,vector(7,j,polerows(subst(ms[j],x,i-1)))),
             vector(6,i,polerows(subst(T,x,i-1))),data[1],seed]));
  1;
}
