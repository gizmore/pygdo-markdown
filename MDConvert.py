import markdown

from gdo.base.Render import Mode
from gdo.base.Util import Strings, html


class MDConvert:

    _text: str

    def __init__(self, text: str):
        self._text = text

    def to(self, mode: Mode):
        try:
            method_name = f'to_{mode.name.lower()}'
            if method := getattr(self, method_name):
                return method(self._text)
        except AttributeError:
            return self.to_txt(self._text)

    def to_html(self, text):
        return markdown.markdown(text, extensions=['tables'])

    @staticmethod
    def user_html(text: str) -> str:
        """Render untrusted Markdown for the web, without raw HTML or embeds."""
        import nh3

        parser = markdown.Markdown(extensions=['tables', 'fenced_code'])
        parser.preprocessors.deregister('html_block')
        parser.inlinePatterns.deregister('html')
        return nh3.clean(
            parser.convert(text),
            tags={'a', 'blockquote', 'br', 'code', 'em', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6',
                  'hr', 'li', 'ol', 'p', 'pre', 'strong', 'table', 'tbody', 'td', 'th', 'thead', 'tr', 'ul'},
            attributes={'a': {'href', 'title'}, 'ol': {'start'}},
            url_schemes={'http', 'https', 'mailto'},
        )

    def to_telegram(self, text):
        return html(self.to_html(text))

    def to_irc(self, text):
        return Strings.html_to_text(self.to_html(text))

    def to_txt(self, text):
        return Strings.html_to_text(self.to_html(text))
