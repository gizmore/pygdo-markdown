from gdo.markdown.MarkdownEditor import MarkdownEditor
from gdo.base.GDO_Module import GDO_Module
from gdo.message.editor.GDT_Editor import GDT_Editor


class module_markdown(GDO_Module):

    def gdo_licenses(self) -> dict[str, str]:
        return {'MIT': 'LICENSE'}

    def gdo_dependencies(self) -> list:
        return [
            'message',
        ]

    def gdo_init_gdts(self):
        GDT_Editor.register(MarkdownEditor)
