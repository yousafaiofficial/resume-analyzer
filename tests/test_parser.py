import pytest
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.analyzer.pdf_parser import PDFParser


class TestPDFParser:

    def setup_method(self):
        self.parser = PDFParser()

    def test_invalid_path_raises_error(self):
        """Should raise ValueError for non-existent file."""
        with pytest.raises(ValueError):
            self.parser.extract_text("non_existent_file.pdf")

    def test_clean_text_removes_extra_spaces(self):
        """Should collapse multiple spaces into one."""
        raw = "Python   Developer   with   5   years"
        result = self.parser._clean_text(raw)
        assert "  " not in result

    def test_clean_text_removes_empty_lines(self):
        """Should remove lines with single characters."""
        raw = "Python Developer\n \nMachine Learning\n-\nSQL"
        result = self.parser._clean_text(raw)
        assert result.count('\n') < raw.count('\n')

    def test_clean_text_returns_string(self):
        """Should always return a string."""
        result = self.parser._clean_text("")
        assert isinstance(result, str)