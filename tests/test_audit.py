import unittest
from rtl_audit import audit
class AuditTests(unittest.TestCase):
    def codes(self,s): return {i['code'] for i in audit(s)}
    def test_clean(self): self.assertEqual(audit('<html lang="he" dir="rtl">שלום<img alt=""></html>'),[])
    def test_direction(self): self.assertIn('RTL_ROOT',self.codes('<html lang="he">שלום</html>'))
    def test_arabic(self): self.assertIn('RTL_ROOT',self.codes('<html lang="ar">مرحبا</html>'))
    def test_language(self): self.assertIn('HTML_LANG',self.codes('<html></html>'))
    def test_alt(self): self.assertIn('IMG_ALT',self.codes('<html lang="en"><img></html>'))
    def test_id(self): self.assertIn('DUPLICATE_ID',self.codes('<html lang="en"><p id="x"></p><p id="x"></p></html>'))
    def test_label(self): self.assertNotIn('INPUT_LABEL_REVIEW',self.codes('<html lang="en"><input id="x"><label for="x">Name</label></html>'))
    def test_missing_label(self): self.assertIn('INPUT_LABEL_REVIEW',self.codes('<html lang="en"><input></html>'))
    def test_script(self): self.assertNotIn('RTL_ROOT',self.codes('<html lang="en"><script>שלום</script></html>'))
    def test_invalid_dir(self): self.assertIn('DIR_INVALID',self.codes('<html lang="en" dir="bad"></html>'))

    def test_wrapped_input(self):
        html = '<label>שם <span><input></span></label>'
        self.assertNotIn('INPUT_LABEL_REVIEW', self.codes(html))

    def test_wrapping_label_ends_at_close(self):
        html = '<label>First <input></label>\n<input>'
        lines = [i['line'] for i in audit(html) if i['code'] == 'INPUT_LABEL_REVIEW']
        self.assertEqual(lines, [2])

    def test_explicit_target_takes_precedence(self):
        html = '<label for="other">Name <input></label>\n<input id="other">'
        lines = [i['line'] for i in audit(html) if i['code'] == 'INPUT_LABEL_REVIEW']
        self.assertEqual(lines, [1])

    def test_only_first_labelable_descendant(self):
        html = '<label><input type="HIDDEN"><input>\n<input></label>'
        lines = [i['line'] for i in audit(html) if i['code'] == 'INPUT_LABEL_REVIEW']
        self.assertEqual(lines, [2])
        for first in ('<button></button>', '<textarea></textarea>', '<input type="submit">'):
            with self.subTest(first=first):
                self.assertIn('INPUT_LABEL_REVIEW', self.codes('<label>'+first+'<input></label>'))
