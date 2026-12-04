\\ From the project root: uv run --python 3.13 --with cypari==2.5.7 python -B -c 'from cypari import pari; pari.read("verify_genus_two_rank_588.gp")'
check(ok, message) = if(!ok, error(message));

local_square(K, pr, a) = {
  if(pr.p == 2, return(nfislocalpower(K, pr, a, 2)));
  my(v = idealval(K, a, pr));
  if(v % 2, return(0));
  my(pi = nfbasistoalg(K, pr.gen[2]));
  check(idealval(K, pi, pr) == 1, "local uniformizer");
  \\ At the odd primes used here the residue group is cyclic of even order.
  ideallog(K, a / pi^v, idealstar(K, pr))[1] % 2 == 0;
}

projectively_square(K, primes, scalars, a) = {
  foreach(scalars, c, if(prod(i=1, #primes, local_square(K, primes[i], a*c)), return(1)));
  0;
}

rank_certificate() = {
  my(f = x^6+26*x^5+935*x^4+15420*x^3+25615*x^2-443510*x-3797527);
  my(g = (z^2+1)^3-28, K = bnfinit(g, 1));
  my(theta = Mod(-2*z^5/9+2*z^4/3+z^3/3-z^2+25*z/3-6, g));
  check(polisirreducible(g) && minpoly(theta) == f, "root field identification");
  check(abs(poldisc(f)) == 2^38*3^25*7^20, "bad primes of displayed model");
  check(bnfcertify(K) == 1 && K.disc == 16595712 && K.sign == [2,2], "certified sextic field");
  check(K.cyc == [3] && K.tu[1] == 2 && #K.fu == 3, "ordinary classes and units");
  my(S = [2,3,7], decomposition = apply(p -> idealprimedec(K,p), S));
  my(types = apply(v -> vecsort(apply(pr -> [pr.e,pr.f],v)), decomposition));
  check(types == [[[6,1]],[[1,1],[1,1],[4,1]],[[3,2]]], "local field degrees");

  my(dyadic = [1,-1,5,-5,2,-2,10,-10], triadic = [1,2,3,6]);
  my(pr2 = decomposition[1], pr3 = decomposition[2]);
  check([a | a <- dyadic, local_square(K,pr2[1],a)] == [1], "no quadratic subfield at two");
  my(r2 = -90, r3 = -53, b2 = r2-theta, b3 = r3-theta);
  check(subst(f,x,r2)%8 == 1 && valuation(subst(f,x,r3),3) == 8 && (subst(f,x,r3)/3^8)%3 == 1, "local points at 2 and 3");
  check(!projectively_square(K,pr2,dyadic,b2) && !projectively_square(K,pr3,triadic,b3), "local image generators");

  my(gens = List(concat([-1], K.fu)));
  foreach(decomposition, v, foreach(v, pr,
    my(I = idealpow(K,pr,3), principal = bnfisprincipal(K,I,3));
    check(principal[1] == 0*principal[1] && idealhnf(K,principal[2]) == I, "principal cube of prime ideal");
    listput(gens,nfbasistoalg(K,principal[2]));
  ));
  check(#gens == 9, "global generators");
  my(counts = [0,0,0,0]);
  for(mask=0, 2^#gens-1,
    my(a = prod(i=1,#gens,if(bittest(mask,i-1),gens[i],1)));
    if(!issquare(nfeltnorm(K,a)), next);
    my(ok2 = projectively_square(K,pr2,dyadic,a) || projectively_square(K,pr2,dyadic,a/b2));
    my(ok3 = projectively_square(K,pr3,triadic,a) || projectively_square(K,pr3,triadic,a/b3));
    counts += [1,ok2,ok3,ok2 && ok3];
  );
  check(counts == [64,32,32,32], "global norm and local image counts");
  print("Norm, dyadic, triadic, joint counts = ", counts, "; 32/16 = 2 projective classes");

  my(fsmall = 6*x^6-12*x^5-60*x^4-90*x^3-30*x^2-24*x-15);
  check(subst(f,x,(-23*x-4)/(x+2))*(x+2)^6 == 3528^2*fsmall, "coordinate change");
  check(Mod(fsmall-(6*x+3/2)^2,2*x^2+1) == 0, "rational quadratic divisor");
  my(dclass = 3*theta^2+26*theta+187);
  check(2*(2*theta+4)^2+(theta+23)^2 == 3*dclass, "projective class of divisor");
  check(!projectively_square(K,pr2,dyadic,dclass) && projectively_square(K,pr2,dyadic,dclass/b2), "divisor at 2");
  check(!projectively_square(K,pr3,triadic,dclass) && projectively_square(K,pr3,triadic,dclass/b3), "divisor at 3");
  check(apply(p->subst(hyperellcharpoly(Mod(1,p)*f),x,1),[5,11,13]) == [26,178,183], "rational torsion bound");
  print("Quadratic divisor represents the nonidentity class; genus-two rank = 2");
}

eligibility_and_dyadic_class() = {
  my(L=1+50*x+276*x^2+3182*x^3+33427*x^4);
  my(M=1-4*x-426*x^2-6916*x^3-8207*x^4);
  my(N=1+26*x+935*x^2+15420*x^3+25615*x^4-443510*x^5-3797527*x^6);
  check(32*L^3+49*M^3 == (9*N)^2 && subst([L,M,N],x,0) == [1,1,1], "signed reconstruction and seed");
  check(subst([L,M,N,deriv(M)],x,-2)%7 == [4,0,1,4], "Hensel disk at 7");
  my(K=bnfinit(z^3-28,1), pr=idealprimedec(K,2)[1]);
  check(bnfcertify(K) == 1 && K.cyc == [3] && [pr.e,pr.f] == [3,1], "companion cubic field");
  my(delta=8+z^2, eps=(z^2-2*z-2)/6);
  check(Mod(delta*eps-(z^2+2*z-12),z^3-28) == 0, "second norm class");
  check(!nfislocalpower(K,pr,delta,2) && !nfislocalpower(K,pr,delta*eps,2), "both global classes nonsquare at 2");
  print("Seed 32+49=81, unit derivative at 7, two nonsquare dyadic classes in the cubic field");
}

rank_certificate();
eligibility_and_dyadic_class();
