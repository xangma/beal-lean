\\ Replay with gp -fq < verify_cubic_target_conductors.gp
check(ok, message) = if(!ok, error(message));

odd_target() = {
  my(total=0, m, expected, red);
  for(L=1, 32, for(M=1, 32,
    m=valuation(M,2);
    if(m>2 || valuation(L,2)<m+1, next);
    expected=if(m==0,
      if(M%4==3, [4,2], if(L%4==2, [3,3], [2,4])),
      if(m==1, [6,2], if((M/4)%4==3, [4,-1], [2,-4])));
    red=elllocalred(ellinit([L,M]),2);
    check([red[1],red[2]]==expected, Str("odd target, L=",L,", M=",M));
    total++;
  ));
  check(total==336,"odd-target residue count");
  print(total," dyadic coefficient residues passed (conductor and Kodaira type)");
}

even_term() = {
  my(F,b,J,u,v,E,d,total=0,toric=0);
  for(h=3,6, foreach([1,5,7,11], a,
    F=2^h*3^5; b=F-a;
    J=ellinit([3*a*b,a*b*(a-b)]);
    check(elllocalred(J,3)[1]==2 && valuation(J.j,3)==-7,"cubic at three");
    if(h>=5,
      d=27*a*b*(a-b)/2;
      check(elllocalred(J,2)[1]==if(d%4==1,1,4),"cubic torus at two");
      toric++;
    );
    u=if(a%4==3,a,b); v=-F;
    E=ellinit([0,v-u,0,-u*v,0]);
    check(elllocalred(E,3)[1]==1 && valuation(E.disc,3)==10,"classical at three");
    check(elllocalred(E,2)[1]==if(h==3,3,if(h==4,0,1)),"classical at two");
    total++;
  ));
  print(total," signed sums passed at three and at the classical dyadic prime; ",
        toric," cubic dyadic torus checks passed");
}

run() = { odd_target(); even_term(); }
iferr(run(), err, print(err); quit(1))
