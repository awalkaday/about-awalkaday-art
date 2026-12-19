"""
Repair the tags Chromium writes, so that screen readers and reflow modes follow the book. Used by pdf-metadata.py.
Nothing here changes what a page looks like.
"""
import pikepdf
from pikepdf import Array, Dictionary, Name, Operator

PATH = {"m", "l", "c", "v", "y", "h", "re"}
PAINT = {"S", "s", "f", "F", "f*", "B", "B*", "b", "b*", "n", "sh", "Do"}


def kids(element):
    k = element.get("/K")
    return [] if k is None else list(k) if isinstance(k, pikepdf.Array) else [k]


def is_element(k):
    return isinstance(k, pikepdf.Dictionary) and "/S" in k


def repair_tags(pdf):
    root = pdf.Root.StructTreeRoot
    root.RoleMap = Dictionary(Em=Name.Span, Strong=Name.Span)
    moved, levels = {}, []
    stack = [k for k in reversed(kids(root)) if is_element(k)]
    while stack:
        e = stack.pop()
        tag = str(e.S)
        children = kids(e)
        if tag == "/Figure" and "/Alt" not in e and any(is_element(k) for k in children):
            e.S = Name.Div                               # <figure>: a group holding the picture and its caption
        elif tag == "/Caption":
            e.S = Name.P
        elif tag == "/LI":                               # a list item may hold only its label and its body
            body = [k for k in children if not (is_element(k) and str(k.S) in ("/Lbl", "/LBody"))]
            if body:
                box = pdf.make_indirect(Dictionary(Type=Name.StructElem, S=Name.LBody, P=e, K=Array(body)))
                if "/Pg" in e:
                    box.Pg = e.Pg
                for k in body:
                    if is_element(k):
                        k.P = box
                if any(not is_element(k) for k in body):
                    moved[e.objgen] = box
                e.K = Array([k for k in children if is_element(k) and str(k.S) in ("/Lbl", "/LBody")] + [box])
        elif len(tag) == 3 and tag[1] == "H" and tag[2].isdigit():      # no skipped heading level
            level = int(tag[2])
            while levels and levels[-1] >= level:
                levels.pop()
            levels.append(level)
            e.S = Name(f"/H{len(levels)}")
        stack.extend(k for k in reversed(kids(e)) if is_element(k))
    if moved:
        nodes = [root.ParentTree]
        while nodes:
            node = nodes.pop()
            nodes.extend(node.get("/Kids", []))
            nums = node.get("/Nums", [])
            for i in range(1, len(nums), 2):
                value = nums[i]
                if isinstance(value, pikepdf.Array):
                    for j, owner in enumerate(value):
                        if isinstance(owner, pikepdf.Dictionary) and owner.objgen in moved:
                            value[j] = moved[owner.objgen]
                elif value.objgen in moved:
                    nums[i] = moved[value.objgen]


def mark_decoration(pdf):
    """Backgrounds, rules and page furniture outside the tags become artifacts: assistive software skips them."""
    marked = 0
    for page in pdf.pages:
        out, depth, opened = [], 0, False
        for ins in pikepdf.parse_content_stream(page):
            op = str(ins.operator)
            if op in ("BDC", "BMC"):
                depth += 1
            elif op == "EMC":
                depth -= 1
            begins = op in PATH or op in PAINT or op == "BT"
            if begins and depth == 0 and not opened:
                out.append(pikepdf.ContentStreamInstruction([Name.Artifact], Operator("BMC")))
                opened, marked = True, marked + 1
                until = "ET" if op == "BT" else None
            out.append(ins)
            if opened and (op == until if until else op in PAINT):
                out.append(pikepdf.ContentStreamInstruction([], Operator("EMC")))
                opened = False
        if depth or opened:
            raise SystemExit(f"page {page.index + 1}: marked content is not balanced")
        page.obj.Contents = pdf.make_stream(pikepdf.unparse_content_stream(out))
    return marked
