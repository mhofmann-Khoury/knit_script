import module_with_state;
LIMIT = 99;
assert module_with_state.get_limit() == 3, "module function must see its own LIMIT";
assert LIMIT == 99;
