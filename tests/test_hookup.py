from unittest import TestCase

from bs4 import BeautifulSoup

from hookup import get_entity_from_xml_record_entity


class MetadataTests(TestCase):
    def creators(self, elements):
        xml = (
            '<record xmlns:dc="http://purl.org/dc/elements/1.1/">'
            f'<metadata>{elements}</metadata></record>'
        )
        record = BeautifulSoup(xml, "lxml-xml").record
        return get_entity_from_xml_record_entity(record, "dc:creator")

    def test_empty_first_element_does_not_hide_later_values(self):
        self.assertEqual(self.creators("<dc:creator/><dc:creator>A</dc:creator>"), ["A"])

    def test_empty_elements_between_values_are_skipped(self):
        creators = self.creators(
            "<dc:creator>A</dc:creator><dc:creator/><dc:creator>B</dc:creator>"
        )
        self.assertEqual(creators, ["A", "B"])

    def test_no_values(self):
        self.assertEqual(self.creators("<dc:title>Title</dc:title>"), [])
        self.assertEqual(self.creators("<dc:creator/><dc:creator/>"), [])
