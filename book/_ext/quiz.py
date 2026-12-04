# {quiz} directive -> static html for _static/quiz.js
# body: question line(s), then "- option" lines; mark the right one w/ trailing " *"
# question lines indented 4 sp -> code block; `x` -> inline code
import re
from html import escape

from docutils import nodes
from docutils.parsers.rst import Directive, directives


def inline(s):
    return re.sub(r"`([^`]+)`", r"<code>\1</code>", escape(s))


def question(lines):
    # ret html: text lines -> <p class="q">, runs of 4-sp indented lines -> <pre>
    out, code = [], []
    for l in lines + [""]:
        if l.startswith("    "):
            code.append(escape(l[4:]))
            continue
        if code:
            out.append(f'<pre class="q-code"><code>{chr(10).join(code)}</code></pre>')
            code = []
        if l.strip():
            out.append(f'<p class="q">{inline(l.strip())}</p>')
    return "".join(out)


class Quiz(Directive):
    has_content = True
    option_spec = {"explain": directives.unchanged}

    def run(self):
        q = [l for l in self.content if not l.startswith("- ")]
        opts = [l[2:] for l in self.content if l.startswith("- ")]
        right = [i for i, o in enumerate(opts) if o.endswith(" *")]
        if len(right) != 1:
            raise self.error("quiz needs exactly one option ending in ' *'")
        btns = "".join(
            f'<button type="button" data-choice="{i}" aria-pressed="false">{inline(o.removesuffix(" *"))}</button>'
            for i, o in enumerate(opts))
        html = (f'<div class="quiz" data-answer="{right[0]}" data-explain="{escape(self.options.get("explain", ""))}">'
                f'{question(q)}{btns}<p class="feedback" aria-live="polite"></p></div>')
        return [nodes.raw("", html, format="html")]


def setup(app):
    app.add_directive("quiz", Quiz)
    return {"parallel_read_safe": True}
