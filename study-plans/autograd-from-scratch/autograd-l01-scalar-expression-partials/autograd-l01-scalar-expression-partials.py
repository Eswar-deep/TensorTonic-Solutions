def scalar_expression_partials(a: float, b: float, c: float, h: float) -> tuple[float, float, float, float]:
    """
    Returns the expression value and numerical partials for a, b, and c.
    """
    def s_e(x,y,z):
        return (x*y)+z

    x=s_e(a,b,c)
    return (x, (s_e(a+h,b,c)-x)/h, (s_e(a,b+h,c)-x)/h, (s_e(a,b,c+h)-x)/h)