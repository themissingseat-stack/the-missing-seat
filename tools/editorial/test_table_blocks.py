"""Run: python3 tools/editorial/test_table_blocks.py"""
from pathlib import Path
import ast
import unittest

source = Path(__file__).with_name("build.py").read_text()
tree = ast.parse(source)
# Load only renderer helpers; avoid build.py's template and filesystem side effects.
wanted = {"esc", "inline", "blocks"}
nodes = [n for n in tree.body if isinstance(n, (ast.Import, ast.ImportFrom)) or
         isinstance(n, ast.FunctionDef) and n.name in wanted]
namespace = {}
exec(compile(ast.Module(body=nodes, type_ignores=[]), str(Path(__file__)), "exec"), namespace)
blocks = namespace["blocks"]

class TableBlocksTests(unittest.TestCase):
    def test_normal_table(self):
        rendered = blocks(["| A | B |", "|---|---|", "| 1 | 2 |"])
        self.assertIn('<th scope="col">A</th>', rendered)
        self.assertIn("<td>2</td>", rendered)
        self.assertIn('style="overflow-x:auto"', rendered)

    def test_table_before_adjacent_list(self):
        rendered = blocks(["| A |", "|---|", "| 1 |", "- after"])
        self.assertLess(rendered.index("<table>"), rendered.index("<ul>"))

    def test_list_before_adjacent_table(self):
        rendered = blocks(["- before", "| A |", "|---|", "| 1 |"])
        self.assertLess(rendered.index("<ul>"), rendered.index("<table>"))

    def test_separator_without_header_does_not_crash(self):
        self.assertEqual(blocks(["|---|---|"]), "<p>|---|---|</p>")

    def test_cell_text_is_escaped(self):
        rendered = blocks(["| <script> |", "|---|", "| & |"])
        self.assertIn("&lt;script&gt;", rendered)
        self.assertIn("&amp;", rendered)

if __name__ == "__main__":
    unittest.main()
