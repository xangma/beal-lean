\\ Check the two sign patterns in JointFreyComparisons.md using Tate's algorithm.
frey(a,b) = ellinit([0,b-a,0,-a*b,0]);

retained(E,p) = {
  my(N = ellglobalred(E)[1], D = ellminimalmodel(E).disc);
  my(Q = factor(N)[,1]~);
  if(valuation(N,2) != 1 || valuation(D,2)%p == 0 || ellap(E,2) != 1,
    error("expected retained split reduction at 2"));
  if(N%p == 0, error("expected good reduction at the residual prime"));
  foreach(Q,q, if(valuation(N,q) != 1, error("expected semistability")));
  select(q -> q != 2 && valuation(D,q)%p != 0, Q);
}

fits(E,Q,d) = {
  foreach(Q,q, if(ellap(E,q) != kronecker(d,q), return(0)));
  1;
}

check_normalizations() = {
  my(count = 0);
  for(X = 2,32, for(Y = 2,32,
    my(H = X+Y, a, b, delta, E, primes);
    if(gcd(X,Y) != 1 || X*Y*H%8, next);
    if(H%2 == 0, a = X; b = -H, X%2 == 0, a = Y; b = X, a = -H; b = Y);
    delta = if(a%4 == 3,1,-1);
    E = frey(delta*a,delta*b);
    primes = factor(X*Y*H)[,1]~;
    foreach(primes,q, if(q != 2,
      my(tangent = if(X%q == 0,-delta*H,Y%q == 0,delta*H,-delta*X));
      if(ellap(E,q) != kronecker(tangent,q), error("tangent sign ",[X,Y,q]));
      count++))));
  print(count," odd-prime signs checked across the three placements of the even term");
}

check_pair(M,m,k,P,Q) = {
  my(j = M-1-m^2, Fs = frey(j,-M), Fr = frey(-1,-k^2));
  my(As = retained(Fs,7), Bs = retained(Fr,5), ds = [1,-1,2,-2]);
  if(gcd(ellglobalred(Fs)[1],ellglobalred(Fr)[1]) != 2,
    error("shared odd conductor"));
  if(!setsearch(Set(As),P) || !setsearch(Set(Bs),Q) || P%8 != 3 ||
     Q%8 != 3 || (P+1)%35 || (Q+1)%35, error("designated primes"));
  if(ellap(Fr,P) != 0 || ellap(Fs,Q) != 0, error("opposite good trace"));
  if(!fits(Fs,As,-M) || !fits(Fr,Bs,1), error("individual sign lists"));
  my(joint = select(d -> fits(Fs,As,-d) && fits(Fr,Bs,d),ds));
  if(M == 32 && #joint != 0, error("forbidden pair survived"));
  if(M == 64 && !setsearch(Set(joint),1), error("missing common square class"));
  print("M=",M,", retained odd levels ",prod(i=1,#As,As[i])," and ",
    prod(i=1,#Bs,Bs[i]),", opposite traces 0, common square classes ",joint);
}

run() = {
  check_normalizations();
  check_pair(32,152020,378776,139,419);
  check_pair(64,239584,9034584,139,1259);
}
iferr(run(),err,print(err);quit(1));
