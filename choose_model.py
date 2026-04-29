from config import LINE_THRESHOLD, COMPLEXITY_THRESHOLD
 
def select_model(code: str):
    lines = code.strip().split("\n")
    n = len(lines)
 
    if n < 10:
        return ["na", n, 0]
 
    try:
        from radon.complexity import cc_visit
        results = cc_visit(code)
        code_complexity = max((r.complexity for r in results), default=0)
        complexity_source = "radon"
    except Exception:
        a = [
            "if", "else", "elif", "for", "while", "break", "continue",
            "switch", "case", "default",
            "match", "when",
            "try", "catch", "finally",
            "except", "raise", "assert",
            "throw", "throws",
            "unwrap", "expect",
        ]
 
        b = [
            "def", "lambda", "async", "await",
            "fn", "async fn",
            "function",
            "inline", "constexpr",
            "class", "abstract", "extends", "implements", "interface",
            "struct", "impl", "trait", "enum", "union",
            "template", "typename", "concept",
            "generic", "type",
            "static", "final", "sealed", "const", "mutable", "volatile",
            "override", "virtual", "synchronized", "transient",
            "public", "private", "protected", "internal", "pub",
            "package", "import", "namespace", "use", "mod", "crate",
        ]
 
        a_sum = sum(code.count(k) for k in a)
        b_sum = sum(code.count(k) for k in b)
        code_complexity = a_sum + 2 * b_sum
        complexity_source = "heuristic"
 
    print(f"Lines: {n}, Complexity: {code_complexity} (via {complexity_source})")
 
    if n <= LINE_THRESHOLD and code_complexity < COMPLEXITY_THRESHOLD:
        return ["mistral-small-latest", n, code_complexity]
    else:
        return ["mistral-large-latest", n, code_complexity]
 