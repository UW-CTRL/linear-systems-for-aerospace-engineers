"""A reusable MyST/Sphinx ``problem`` directive for textbook problem boxes."""

from docutils.parsers.rst import directives
from docutils.parsers.rst.directives.admonitions import Admonition


class ProblemDirective(Admonition):
    """Render purple problem boxes, numbered in order within each chapter."""

    required_arguments = 0
    optional_arguments = 1
    option_spec = dict(Admonition.option_spec, label=directives.unchanged_required)

    def run(self):
        document = self.state.document
        number = document.get("book_problem_count", 0) + 1
        document["book_problem_count"] = number
        subtitle = self.arguments[0] if self.arguments else ""
        title = f"Problem {number}"
        self.arguments = [f"{title}: {subtitle}" if subtitle else title]
        self.options.setdefault("class", []).append("problem")
        if "label" in self.options:
            self.options["name"] = self.options.pop("label")
        return super().run()


def setup(app):
    app.add_directive("problem", ProblemDirective)
    return {
        "version": "1.1",
        "env_version": 1,
        "parallel_read_safe": True,
        "parallel_write_safe": True,
    }
