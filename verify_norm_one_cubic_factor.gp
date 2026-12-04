\\ Replay with gp -fq < verify_norm_one_cubic_factor.gp
check(ok, label) = if(!ok, error(label));

unit_control() = {
  my(K=bnfinit(x^3-21,1), t=Mod(x,x^3-21), theta=t^2, alpha=9-theta);
  my(eta=alpha^3/288, gamma=(t^2+3*t+8)/2, eps=4*t^2+6*t-47);
  my(P=idealprimedec(K,2), checks, idx);
  check(3^4-7^2==2^5 && gcd(3,7)==1 && theta^3==3^2*49, "signed data");
  check(norm(alpha)==288 && norm(eta)==1, "norm identity");
  check(bnfcertify(K)==1 && K.no==3, "certified class group");
  check(norm(eps)==1 && abs(bnfisunit(K,eps)[1])==1, "norm-one generator");
  check(norm(gamma)==1 && eta==eps^2*gamma^5, "nonzero unit exponent");
  checks=Set(vector(#P,i,[P[i].f,nfeltval(K,eta,P[i])]));
  check(checks==[[1,10],[2,-5]], "valuations over two");
  idx=if(P[1].f==1,1,2);
  check(idealhnf(K,gamma)==idealdiv(K,idealpow(K,P[idx],3),2), "ideal root");
  check(Mod(16,25)^3==21 && subst(lift(eta),x,Mod(16,25))^4==Mod(6,25),
    "local obstruction above five");
  print("3^4-7^2=2^5: certified h=3, unit exponent 2 modulo 5, eta^4=6 mod 25");
};

triadic_control() = {
  my(K=nfinit(x^3-118), t=Mod(x,x^3-118), alpha=5+t, eta=alpha^3/243);
  my(P=idealprimedec(K,3), table);
  check(5^3+118==3^5 && valuation(118,2)==1 && norm(alpha)==243 && norm(eta)==1,
    "triadic norm identity");
  table=Set(vector(#P,i,[P[i].e,P[i].f,nfeltval(K,alpha,P[i]),nfeltval(K,eta,P[i])]));
  check(table==[[1,1,4,7],[2,1,1,-7]], "both maximal-order primes above three");
  print("5^3+118=3^5: [e,f,v(alpha),v(eta)] = ",table);
};
companion_control() = {
  my(p=457, L=8128938828911, M=4789118516551);
  my(X=(2*L)^5, Y=49*M^7, F=X^3+7*Y^3, t=Mod(x,Mod(1,p^2)*(x^3-7)));
  check(isprime(p) && isprime(L) && isprime(M), "control primes");
  check(gcd(X,7*Y)==1 && X^3==((2*L)^3)^5 && 7*Y^3==(7*M^3)^7,
    "primitive companion powers");
  check(gcd(F,6*7*X*Y*p)==1 && valuation(F,47)==1, "support and global defect");
  check(znorder(Mod(L,p))==19 && znorder(Mod(M,p))==114, "moving prime orders");
  check(X%p^3==2 && (Y+1)%p^3==0 && F%p^3==1, "unit reference precision");
  check(liftall((2-t)^(3*(p^6-1)))==53012*x^2+65808*x+1, "visible unit class at p");
  print("a=1,b=7,p=457: exact companions 5,7; reference unit visible at p; v_47(F)=1");
};
iferr(unit_control(); triadic_control(); companion_control(), err, print(err); quit(1))
