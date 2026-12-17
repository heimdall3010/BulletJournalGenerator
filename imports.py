"""Shared third-party PDF imports, intentionally re-exported."""

from pypdf import PdfReader, PdfWriter
from reportlab.lib.pagesizes import A4, A5
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas

__all__ = ['A4', 'A5', 'Canvas', 'pdfmetrics', 'TTFont', 'PdfReader', 'PdfWriter']
