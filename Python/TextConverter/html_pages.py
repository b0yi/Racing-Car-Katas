"""This module provides a class for converting text files with page breaks into HTML pages."""

import html as html_converter

# For Python 2, uncomment the following line:
# import cgi as html_converter


class HtmlPagesConverter:
    """A converter for text files containing page breaks, allowing retrieval of HTML-formatted pages."""

    def __init__(self, filename):
        """Initialize the converter by reading the file and recording page break positions.

        Args:
            filename (str): The path to the text file containing page breaks marked by 'PAGE_BREAK'.
        """
        self.filename = filename
        self.page_breaks = [0]
        self._find_page_breaks()

    def _find_page_breaks(self):
        """Helper function to scan the file and populate the page_breaks list with positions."""
        with open(self.filename, "r", encoding="UTF-8") as file:
            while True:
                line = file.readline()
                if not line:
                    break
                line = line.rstrip()
                if "PAGE_BREAK" in line:
                    self.page_breaks.append(file.tell())
        self.page_breaks.append(file.tell())  # Append EOF position

    def get_html_page(self, page_number):
        """Return the HTML-formatted content of the specified page (zero-indexed).

        Args:
            page_number (int): The zero-based index of the page to retrieve.

        Returns:
            str: The HTML content of the page, or an empty string if the page is invalid.

        Raises:
            ValueError: If the page_number is out of range.
        """
        if not isinstance(page_number, int) or page_number < 0 or page_number >= len(self.page_breaks) - 1:
            raise ValueError(f"Invalid page number: {page_number}. Must be between 0 and {len(self.page_breaks) - 2}.")
        
        page_start = self.page_breaks[page_number]
        page_end = self.page_breaks[page_number + 1]
        return self._convert_lines_to_html(page_start, page_end)

    def _convert_lines_to_html(self, page_start, page_end):
        """Helper function to read lines from the file and convert them to HTML.

        Args:
            page_start (int): The starting position in the file.
            page_end (int): The ending position in the file.

        Returns:
            str: The HTML-formatted content.
        """
        html_content = ""
        with open(self.filename, "r", encoding="UTF-8") as file:
            file.seek(page_start)
            while file.tell() < page_end:
                line = file.readline()
                if not line:
                    break
                line = line.rstrip()
                if "PAGE_BREAK" in line:
                    continue
                html_content += html_converter.escape(line, quote=True)
                html_content += "<br />"
        return html_content
