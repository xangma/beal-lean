\\ Reproduce the squarefree (7,19,113) witness in JointPureKernels.md.
\\ Run gp -fq verify_joint_pure_kernels.gp. ECPP may take several minutes.
default(parisizemax, max(default(parisizemax), 750000000));

check_joint_pure_kernels() = {
  my(s = 7, r = 19, p = 113, n = r*s, d = 2*r*p*379, t0 = 23*149);
  my(t = 1+d*n^n*t0, base = (t^s-1)/n^n, ell = (t^s-1)/(s*(t-1)));
  my(small = [2,7,19,23,113,149,379], cofactor = prod(i=1,#small,small[i]));
  if(type(ell)!="t_INT" || base!=cofactor*ell || cofactor!=39040322314 ||
     #Set(small)!=#small || !vecprod(apply(isprime,small)) || ell<=vecmax(small),
     error("Factorization failed"));
  my(cert = primecert(ell));
  if(type(cert)!="t_VEC" || cert[1][1]!=ell || !primecertisvalid(cert),
     error("ECPP certificate failed"));
  print("Certified the ",#digits(ell),"-digit prime in ",#cert," ECPP steps");

  \\ A simple residue root gives a degree-one place in each pure field.
  my(root1 = Mod(9,29), eta = 1+n^s*root1);
  my(root2 = Mod(178,191), xi = t-n^r*root2);
  if(root1^r!=Mod(base,29) || eta^((29-1)/s)!=Mod(23,29) ||
     root2^s!=Mod(base,191) || xi^((191-1)/r)!=Mod(150,191),
     error("Local nonpower witnesses failed"));
  if(1+(n^s)^r*base!=t^s || t^s-(n^r)^s*base!=1,
     error("Pure-field norm identity failed"));

  \\ Outside 2dep only q < p^2/16 can pass the strict trace obstruction.
  my(forced = List(), f, normq, residue);
  forprime(q=3,p^2\16,
    if(n*p%q==0,next);
    f=lcm(znorder(Mod(q,s)^2),znorder(Mod(q,r)^2));
    normq=q^f; residue=(normq+1)%p;
    if(min(residue,p-residue)^2>4*normq,listput(forced,q))
  );
  if(Vec(forced)!=[379],error("Forced-prime list failed"));
  foreach([23,149,379],q,
    f=lcm(znorder(Mod(q,s)^2),znorder(Mod(q,r)^2));
    if(Mod(q,p)^f==1,error("Unexpected resonance at ",q))
  );
  if(ell%(n*p)!=1 || valuation(ell-1,p)!=1 || cofactor^p>=base,
     error("Dominant-prime conditions failed"));
  \\ Multiplication by p negates and exchanges the two indices in the
  \\ period kernel. The resulting root-of-unity factors are p-th powers.
  my(i=1/Mod(s-r,n), j=1/Mod(s+r,n));
  if(p*i!=-j || p*j!=-i,error("Period symmetry failed"));
  print("Both binomial witnesses, all forced primes, weight and period symmetry verified");
};

iferr(check_joint_pure_kernels(), E, print(E); quit(1));
