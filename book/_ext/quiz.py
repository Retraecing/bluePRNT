# {quiz} directive -> static html for _static/quiz.js
# body: question line(s), then "- option" lines; mark the right one w/ trailing " *"
from html import escape

from docutils import nodes
from docutils.parsers.rst import Directive, directives


class Quiz(Directive):
    has_content = True
    option_spec = {"explain": directives.unchanged}

    def run(self):
        q = [l for l in self.content if l.strip() and not l.startswith("- ")]
        opts = [l[2:] for l in self.content if l.startswith("- ")]
        right = [i for i, o in enumerate(opts) if o.endswith(" *")]
        if len(right) != 1:
            raise self.error("quiz needs exactly one option ending in ' *'")
        btns = "".join(
            f'<button type="button" data-choice="{i}" aria-pressed="false">{escape(o.removesuffix(" *"))}</button>'
            for i, o in enumerate(opts))
        html = (f'<div class="quiz" data-answer="{right[0]}" data-explain="{escape(self.options.get("explain", ""))}">'
                f'<p class="q">{escape(" ".join(q))}</p>{btns}<p class="feedback" aria-live="polite"></p></div>')
        return [nodes.raw("", html, format="html")]


def setup(app):
    app.add_directive("quiz", Quiz)
    return {"parallel_read_safe": True}
