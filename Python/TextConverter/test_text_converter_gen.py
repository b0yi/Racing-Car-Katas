import pytest
from text_converter import UnicodeFileToHtmlTextConverter

def test_empty_file(tmp_path):
    file_path = tmp_path / "empty.txt"
    file_path.write_text("")
    converter = UnicodeFileToHtmlTextConverter(str(file_path))
    result = converter.convert_to_html()
    assert result == ""

def test_single_line(tmp_path):
    file_path = tmp_path / "single.txt"
    file_path.write_text("hello world")
    converter = UnicodeFileToHtmlTextConverter(str(file_path))
    result = converter.convert_to_html()
    assert result == "hello world<br />"

def test_multiple_lines(tmp_path):
    file_path = tmp_path / "multi.txt"
    file_path.write_text("line1\nline2\nline3")
    converter = UnicodeFileToHtmlTextConverter(str(file_path))
    result = converter.convert_to_html()
    assert result == "line1<br />line2<br />line3<br />"

def test_html_escaping(tmp_path):
    file_path = tmp_path / "html.txt"
    file_path.write_text('<>&"\'hello')
    converter = UnicodeFileToHtmlTextConverter(str(file_path))
    result = converter.convert_to_html()
    assert result == "&lt;&gt;&amp;&quot;&#x27;hello<br />"

def test_trailing_spaces(tmp_path):
    file_path = tmp_path / "spaces.txt"
    file_path.write_text("hello   \nworld")
    converter = UnicodeFileToHtmlTextConverter(str(file_path))
    result = converter.convert_to_html()
    assert result == "hello<br />world<br />"

def test_empty_line(tmp_path):
    file_path = tmp_path / "emptyline.txt"
    file_path.write_text("hello\n\nworld")
    converter = UnicodeFileToHtmlTextConverter(str(file_path))
    result = converter.convert_to_html()
    assert result == "hello<br /><br />world<br />"