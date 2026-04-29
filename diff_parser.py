def parse_diff_file(diff_file):
    result = {}
    cur_file = None
    cur_lines = []
    line_count = 0

    with open(diff_file, "r", encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")

            if line.startswith("diff --git"):
                parts = line.split()
                if len(parts) >= 3:
                    cur_file = parts[2][2:]  # remove a/
                    result.setdefault(cur_file, [])
                continue

            if line.startswith("+") and not line.startswith("+++"):
                cur_lines.append(line)
                line_count += 1
            else:
                if line_count >= 10:
                    result[cur_file].append("\n".join(cur_lines))
                cur_lines = []
                line_count = 0

        if line_count >= 10 and cur_file:
            result[cur_file].append("\n".join(cur_lines))

    return result


def save_diff_dict(diff_data, out_file="diff_output.py"):
    with open(out_file, "w", encoding="utf-8") as out:
        out.write("diff_dict = {\n")
        for fname, blocks in diff_data.items():
            out.write(f"    {fname!r}: [\n")
            for b in blocks:
                out.write("        '''\n")
                out.write(b)
                if not b.endswith("\n"):
                    out.write("\n")
                out.write("        ''' ,\n")
            out.write("    ],\n")
        out.write("}\n")


# main driver code
data = parse_diff_file("15.diff")
save_diff_dict(data, "diff_output.py")
print("Done! Saved to diff_output.py")
