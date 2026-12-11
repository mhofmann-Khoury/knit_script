def f(r, a, b, c, d, some_func, e=":()"):{
    some_func(b, a + ["bye"], c, r);
}

def f_with_intermediate(r, a, b, c, d, some_func, e=":()"):{
    x = a + ["bye"];
    some_func(b, x, c, r);
}

def g(a, b, c, r):{
    assert a == 10;
    assert b == ["hi", "hi again", "bye"];
    assert c == 3;
    assert r == 1;
}
