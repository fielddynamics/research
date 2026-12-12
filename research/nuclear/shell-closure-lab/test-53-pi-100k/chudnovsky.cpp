// Independent pi enclosure using only integer arithmetic (GMP).
// Build: g++ -O3 -std=c++17 chudnovsky.cpp -lgmpxx -lgmp -o pi_check
#include <gmpxx.h>
#include <iostream>
#include <stdexcept>
#include <string>

struct Sum {
    mpz_class p, q, t;
};

Sum term(unsigned long k) {
    if (k == 0) return {1, 1, 13591409};
    mpz_class p = mpz_class(6*k-5)*(2*k-1)*(6*k-1);
    mpz_class q = mpz_class(k)*k*k*mpz_class("10939058860032000"); // 640320^3 / 24
    mpz_class t = p*(mpz_class(545140134)*k+13591409);
    if (k%2) t = -t;
    return {p,q,t};
}

Sum join(Sum a, const Sum& b) {
    a.t *= b.q;
    mpz_addmul(a.t.get_mpz_t(), a.p.get_mpz_t(), b.t.get_mpz_t());
    a.p *= b.p;
    a.q *= b.q;
    return a;
}

Sum split(unsigned long i, unsigned long j) {
    if (j-i==1) return term(i);
    auto mid = i+(j-i)/2;
    return join(split(i,mid),split(mid,j));
}

int main(int argc, char** argv) {
    if (argc != 2) return 2;
    const auto n=std::stoul(argv[1]);
    if (n>100000000 || n==0) return 2;
    const unsigned long guard=96, bits=3*n+guard;
    const auto terms=2*(bits/92+5);  // even number, ends with negative summand
    Sum lower=split(0,terms);
    Sum upper=join(lower,term(terms));
    // pi = 426880 sqrt(10005) / sum. Floor the scaled root.
    mpz_class radicand=mpz_class(10005) << (2*bits);
    mpz_class root=sqrt(radicand);
    mpz_class a=((root*426880*upper.q)/upper.t)>>guard;
    mpz_class b=(((root+1)*426880*lower.q)/lower.t)>>guard;
    if (a!=b) throw std::runtime_error("Enclosure too wide");
    std::string digits=a.get_str(8);
    if (digits.size()!=n+1 || digits[0]!='3') return 3;
    std::cout << digits;
    return std::cout ? 0 : 4;
}
