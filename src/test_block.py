import unittest

from block import (
    BlockType,
    block_to_block_type,
    markdown_to_blocks,
    markdown_to_html_node,
)


class TestBlock(unittest.TestCase):
    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )

    def test_markdown_to_blocks_excessive_newlines(self):
        md = """


# Heading


Paragraph one.



Paragraph two.


"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "# Heading",
                "Paragraph one.",
                "Paragraph two.",
            ],
        )

    def test_markdown_to_blocks_empty(self):
        self.assertEqual(markdown_to_blocks(""), [])
        self.assertEqual(markdown_to_blocks("   \n\n   \n"), [])

    def test_block_to_block_types(self):
        self.assertEqual(block_to_block_type("# heading 1"), BlockType.HEADING)
        self.assertEqual(block_to_block_type("###### heading 6"), BlockType.HEADING)
        self.assertEqual(
            block_to_block_type("####### too many hashes"), BlockType.PARAGRAPH
        )
        self.assertEqual(block_to_block_type("#no-space"), BlockType.PARAGRAPH)

        self.assertEqual(block_to_block_type("```\ncode\n```"), BlockType.CODE)
        self.assertEqual(block_to_block_type("```single line```"), BlockType.PARAGRAPH)

        self.assertEqual(block_to_block_type("> quote\n> more quote"), BlockType.QUOTE)
        self.assertEqual(block_to_block_type(">no space\n> allowed"), BlockType.QUOTE)
        self.assertEqual(block_to_block_type("> quote\nnot quote"), BlockType.PARAGRAPH)

        self.assertEqual(
            block_to_block_type("- item 1\n- item 2"),
            BlockType.UNORDERED_LIST,
        )
        self.assertEqual(
            block_to_block_type("- item 1\n-bad item"),
            BlockType.PARAGRAPH,
        )

        self.assertEqual(
            block_to_block_type("1. first\n2. second\n3. third"),
            BlockType.ORDERED_LIST,
        )
        self.assertEqual(
            block_to_block_type("1. first\n3. skipped"),
            BlockType.PARAGRAPH,
        )
        self.assertEqual(
            block_to_block_type("2. starts at two"),
            BlockType.PARAGRAPH,
        )

        self.assertEqual(
            block_to_block_type("Just a normal paragraph\nwith two lines."),
            BlockType.PARAGRAPH,
        )

    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )

    def test_codeblock(self):
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )

    def test_headings(self):
        md = """
# Heading 1

### Heading **3**
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><h1>Heading 1</h1><h3>Heading <b>3</b></h3></div>",
        )

    def test_blockquote(self):
        md = """
> This is a
> blockquote with _italic_ text
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><blockquote>This is a blockquote with <i>italic</i> text</blockquote></div>",
        )

    def test_lists(self):
        md = """
- Unordered item 1
- Unordered **item** 2

1. Ordered item 1
2. Ordered _item_ 2
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ul><li>Unordered item 1</li><li>Unordered <b>item</b> 2</li></ul><ol><li>Ordered item 1</li><li>Ordered <i>item</i> 2</li></ol></div>",
        )


if __name__ == "__main__":
    unittest.main()
