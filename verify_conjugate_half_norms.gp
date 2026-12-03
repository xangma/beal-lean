\\ gp -q -f verify_conjugate_half_norms.gp
check_symbolic() = {
  my(P=x*(x+2)^3-t*(2*x+1)^3, num=x*(x+2), den=2*x+1);
  my(Q=y^4-4*t*y^3+6*t*y^2-4*t*y+t^2);
  if(polresultant(P,den*y-num,x)!=-27*Q || poldisc(Q,y)!=-6912*(t*(1-t))^4,
    error("Generic quartic or discriminant"));
  if([polresultant(P,num,x),polresultant(P,den-num,x),polresultant(P,den,x)]!=
      -27*[t^2,(1-t)^2,1], error("Generic coordinate norms"))
};

check_place(K,C,j,X,Y,q) = {
  my(H=X+Y, M=X*Y*H, m=valuation(M,q));
  my(w=if(X%q==0,j,if(Y%q==0,1-j,1/j)), places=idealprimedec(K,q));
  my(types=vecsort(apply(v->[v.e,v.f],places)), residue_sum=sum(i=1,#places,places[i].f));
  my(vals=vecsort(concat(apply(v->vector(v.e*v.f,k,idealval(K,w,v)/v.e),places))));
  my(expected, expected_sum);
  if(q!=2 || m>=5,
    my(s=if(q==2,2,0), triple=(m+s)/3);
    expected=[triple,triple,triple,m-s];
    if(types!=vecsort(concat([[1,1]],apply(v->[v.e,v.f],idealprimedec(C,q)))),
      error("Distinguished rational root and cubic algebra at ",[X,Y,q])),
    expected=vector(4,i,m/2);
    if(types!=[if(m==3,[4,1],[1,4])],error("Exceptional dyadic type at ",[X,Y]))
  );
  if(q==2,
    expected_sum=if(m==3,1,if((m+2)%3,2,4)),
    if(q==3,
      my(unit=4*M/3^m % 9);
      expected_sum=if(m%3==0 && (unit==1 || unit==8),3,2),
      expected_sum=if(m%3,2,4);
      if(valuation(abs(K.disc),q)!=4-residue_sum,error("Tame discriminant at ",[X,Y,q]))
    )
  );
  if(vals!=expected || residue_sum!=expected_sum,error("Radical or slopes at ",[X,Y,q]));
  residue_sum
};

check_fibre(X,Y) = {
  my(H=X+Y,M=X*Y*H,t=X/H,m=valuation(M,2));
  my(pol=x^4-4*X*x^3+6*X*H*x^2-4*X*H^2*x+X^2*H^2, cub=x^3-4*M);
  if(gcd(X,Y)!=1 || m<3 || !polisirreducible(pol) || !polisirreducible(cub),
    error("Control must have an irreducible quartic and irreducible cubic at ",[X,Y]));
  my(K=nfinit(pol), C=nfinit(cub), j=Mod(x,pol)/H, z=j*(t-j^2)/(2*t*(1-j)));
  if(K.sign!=[2,1] || z*(z+2)^3!=t*(2*z+1)^3 || z*(z+2)!=j*(2*z+1),
    error("Embeddings or recovery of the half at ",[X,Y]));
  if(poldisc(pol)!=-6912*M^4 || K.disc!=C.disc*4^(m==3)*9^(M%3!=0),
    error("Order or field discriminant at ",[X,Y]));
  my(a=idealadd(K,z,1), prod=idealadd(K,z*(z+2),2*z+1));
  my(bad=idealdiv(K,prod,idealpow(K,a,2)), D=idealdiv(K,2*z+1,prod));
  my(A=idealmul(K,D,j), B=idealmul(K,D,1-j));
  if(idealnorm(K,a)!=1/H || idealnorm(K,bad)!=27 ||
     [idealnorm(K,A),idealnorm(K,B),idealnorm(K,D)]!=[X^2,Y^2,H^2] ||
     idealnorm(K,idealadd(K,A,B))!=1, error("Normalized ideals at ",[X,Y]));
  my(support=factor(M)[,1], norm_rad=1, v3=valuation(M,3), eps=3);
  foreach(support,q,norm_rad*=q^check_place(K,C,j,X,Y,q));
  if(!v3,
    my(pr=idealprimedec(K,3));
    if(#pr!=1 || pr[1].e!=4 || idealval(K,z-1,pr[1])!=3,
      error("Nonbase prime three at ",[X,Y])),
    if(v3%3==0, my(u=4*M/3^v3%9); eps=if(u==1 || u==8,0,1))
  );
  if(norm_rad*abs(K.disc)!=vecprod(support)^4 * 2^(m==3) * 3^eps,
    error("Global radical-discriminant formula at ",[X,Y]))
};

verify() = {
  check_symbolic();
  for(m=3,7,check_fibre(1,2^m-1); check_fibre(1,2^m));
  foreach([[27,32],[27,64],[8,125],[343,8],[343,24]],v,check_fibre(v[1],v[2]));
  print("Generic resultants and discriminant passed. All 15 primitive additive controls passed the maximal-order, valuation and ideal-norm checks.")
};
iferr(verify(),E,print(E); quit(1));
quit(0);
