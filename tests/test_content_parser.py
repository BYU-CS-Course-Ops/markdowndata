import pytest

import markdowndata
from markdowndata.content_parser import detect_value_type


@pytest.mark.parametrize("language", ["", "yaml"])
@pytest.mark.parametrize("with_heading", [False, True])
def test_loads_preserves_sole_fenced_yaml_example(language, with_heading):
    fence = f"```{language}\n===\nname: example\n===\n```"
    markdown = f"# Example\n\n{fence}" if with_heading else fence

    expected = {"Example": fence} if with_heading else fence
    assert markdowndata.loads(markdown) == expected


def test_loads_still_parses_ordinary_yaml():
    assert markdowndata.loads("===\nname: actual\n===") == {"name": "actual"}


@pytest.mark.parametrize("yaml_position", ["before", "after"])
def test_loads_selects_yaml_outside_fenced_example(yaml_position):
    fenced_example = "```yaml\n===\nvalue: fenced\n===\n```"
    actual_yaml = "===\nvalue: actual\n==="
    markdown = (
        f"{actual_yaml}\n\n{fenced_example}"
        if yaml_position == "before"
        else f"{fenced_example}\n\n{actual_yaml}"
    )

    assert markdowndata.loads(markdown) == {"value": "actual"}


def test_loads_does_not_parse_invalid_yaml_inside_fence():
    markdown = "```yaml\n===\nvalue: [unterminated\n===\n```"

    assert markdowndata.loads(markdown) == markdown


@pytest.mark.parametrize(
    "fenced_yaml",
    [
        "```\n===\nvalue: example\n===\n```",
        "````yaml\n===\nvalue: example\n===\n````",
        "~~~yaml\n===\nvalue: example\n===\n~~~",
        "```yaml\n===\nvalue: example\n===\n",
    ],
)
def test_detect_value_type_ignores_yaml_inside_fences(fenced_yaml):
    assert detect_value_type(fenced_yaml) == "md_text"


def test_yaml_delimiters_cannot_match_across_fence():
    markdown = "===\nvalue: outside\n```yaml\nexample\n```\n==="

    assert detect_value_type(markdown) == "md_text"
