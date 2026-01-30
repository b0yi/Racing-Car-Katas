# This is for Python 3
import html as html_converter
import os

# for Python 2 uncomment this line
#import cgi as html_converter

class UnicodeFileToHtmlTextConverter(object):
    """
    A class to convert the contents of a Unicode text file to HTML format.
    Each line is HTML-escaped and followed by a <br /> tag.
    """

    def __init__(self, full_filename_with_path):
        """
        Initializes the converter with the full path to the file.

        Args:
            full_filename_with_path (str): The full path to the input file.
        """
        self.full_filename_with_path = full_filename_with_path

    def convert_to_html(self):
        """
        Converts the file contents to HTML by escaping each line and adding <br /> tags.

        Returns:
            str: The HTML representation of the file contents.
        """
        if not os.path.isfile(self.full_filename_with_path):
            return ""

        try:
            with open(self.full_filename_with_path, "r") as file_handle:
                html_output = ""
                for current_line in file_handle:
                    processed_line = self._process_line(current_line)
                    html_output += processed_line
                return html_output
        except IOError as error:
            # Centralized error handling: log or handle file I/O errors
            print(f"Error reading file: {error}")
            return ""

    def _process_line(self, current_line):
        """
        Processes a single line by stripping whitespace, escaping HTML, and adding a <br /> tag.

        Args:
            current_line (str): The line to process.

        Returns:
            str: The processed HTML string for the line.
        """
        stripped_line = current_line.rstrip()
        escaped_line = html_converter.escape(stripped_line, quote=True)
        return escaped_line + "<br />"
