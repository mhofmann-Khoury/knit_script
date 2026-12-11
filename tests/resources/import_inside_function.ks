def use_import():{
    import importable_ks;
    return importable_ks.function();
}
assert use_import() == "cat";
print f"{importable_ks} should raise Name error";
