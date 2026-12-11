def f(r, a, b, c, d, some_func, e=":()"):{
    some_func(b, a + ["bye"], c, r);
}

def g(a, b, c, r):{
    assert a == 10;
    assert b == ["hi", "hi again", "bye"];
    assert c == 3;
    assert r == 1;
}

f(r=1, a=["hi", "hi again"], b=10, c=3, d=4, some_func=g);
