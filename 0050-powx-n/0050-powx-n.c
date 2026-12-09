double myPow(double x, int n) {
    if (n == 0) return 1.0;
    return (n % 2 ? (n > 0 ? x : 1.0 / x) : 1.0) * myPow(x * x, n / 2);
}