import pytest
import tempfile
import os
from html_pages import HtmlPagesConverter

class TestHtmlPagesConverter:

    def test_single_page_no_breaks(self):
        with tempfile.NamedTemporaryFile(mode='w', delete=False, encoding='utf-8') as f:
            f.write("Hello World\n")
            f.write("Second line\n")
            temp_filename = f.name
        try:
            converter = HtmlPagesConverter(temp_filename)
            html = converter.get_html_page(0)
            assert html == "Hello World<br />Second line<br />"
        finally:
            os.unlink(temp_filename)

    def test_two_pages_with_breaks(self):
        with tempfile.NamedTemporaryFile(mode='w', delete=False, encoding='utf-8') as f:
            f.write("Page 1 Line 1\n")
            f.write("PAGE_BREAK\n")
            f.write("Page 2 Line 1\n")
            f.write("PAGE_BREAK\n")
            f.write("Page 3 Line 1\n")
            temp_filename = f.name
        try:
            converter = HtmlPagesConverter(temp_filename)
            html_page0 = converter.get_html_page(0)
            assert html_page0 == "Page 1 Line 1<br />"
            html_page1 = converter.get_html_page(1)
            assert html_page1 == "Page 2 Line 1<br />"
            html_page2 = converter.get_html_page(2)
            assert html_page2 == "Page 3 Line 1<br />"
        finally:
            os.unlink(temp_filename)

    def test_page_with_special_characters(self):
        with tempfile.NamedTemporaryFile(mode='w', delete=False, encoding='utf-8') as f:
            f.write("Line with <tag> & \"quotes\"\n")
            f.write("PAGE_BREAK\n")
            f.write("Normal line\n")
            temp_filename = f.name
        try:
            converter = HtmlPagesConverter(temp_filename)
            html_page0 = converter.get_html_page(0)
            assert html_page0 == "Line with &lt;tag&gt; &amp; &quot;quotes&quot;<br />"
            html_page1 = converter.get_html_page(1)
            assert html_page1 == "Normal line<br />"
        finally:
            os.unlink(temp_filename)

    def test_empty_file(self):
        with tempfile.NamedTemporaryFile(mode='w', delete=False, encoding='utf-8') as f:
            temp_filename = f.name
        try:
            converter = HtmlPagesConverter(temp_filename)
            html = converter.get_html_page(0)
            assert html == ""
        finally:
            os.unlink(temp_filename)

    def test_page_break_at_start(self):
        with tempfile.NamedTemporaryFile(mode='w', delete=False, encoding='utf-8') as f:
            f.write("PAGE_BREAK\n")
            f.write("Content after break\n")
            temp_filename = f.name
        try:
            converter = HtmlPagesConverter(temp_filename)
            html_page0 = converter.get_html_page(0)
            assert html_page0 == ""
            html_page1 = converter.get_html_page(1)
            assert html_page1 == "Content after break<br />"
        finally:
            os.unlink(temp_filename)

    def test_multiple_breaks_in_sequence(self):
        with tempfile.NamedTemporaryFile(mode='w', delete=False, encoding='utf-8') as f:
            f.write("Line 1\n")
            f.write("PAGE_BREAK\n")
            f.write("PAGE_BREAK\n")
            f.write("Line 2\n")
            temp_filename = f.name
        try:
            converter = HtmlPagesConverter(temp_filename)
            html_page0 = converter.get_html_page(0)
            assert html_page0 == "Line 1<br />"
            html_page1 = converter.get_html_page(1)
            assert html_page1 == ""
            html_page2 = converter.get_html_page(2)
            assert html_page2 == "Line 2<br />"
        finally:
            os.unlink(temp_filename)