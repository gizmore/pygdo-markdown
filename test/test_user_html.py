import unittest
from unittest.mock import patch

from gdo.markdown.MDConvert import MDConvert
from gdo.markdown.module_markdown import module_markdown


class UserMarkdownTest(unittest.IsolatedAsyncioTestCase):
    def test_formats_headings_lists_and_code(self):
        html = MDConvert.user_html('# Heading\n\n- first\n- second\n\n```\n<b>code</b>\n```')
        self.assertIn('<h1>Heading</h1>', html)
        self.assertIn('<li>first</li>', html)
        self.assertIn('<pre><code>&lt;b&gt;code&lt;/b&gt;', html)

    def test_escapes_raw_html_blocks_unsupported_links_and_omits_images(self):
        html = MDConvert.user_html('<b>literal</b>\n\n[valid](https://example.test) '
                                   '[invalid](unsupported:example) ![image](https://example.test/pixel.png)')
        self.assertIn('&lt;b&gt;literal&lt;/b&gt;', html)
        self.assertIn('href="https://example.test"', html)
        self.assertNotIn('unsupported:', html)
        self.assertNotIn('<img', html)
        self.assertNotIn('pixel.png', html)

    async def test_install_does_not_change_default_message_editor(self):
        with patch('gdo.message.module_message.module_message.instance') as message:
            await module_markdown().gdo_install()
        message.assert_not_called()
