from django.test import TestCase
from django.contrib.auth.models import User
from django.core.files.uploadedfile import SimpleUploadedFile
from .models import Document,Share
class WorkflowTests(TestCase):
    def setUp(self):
        self.a=User.objects.create_user('alice',password='testpass123'); self.b=User.objects.create_user('bob',password='testpass123'); self.d=Document.objects.create(owner=self.a); self.url=f'/doc/{self.d.pk}/'
    def test_sharing(self):
        self.client.force_login(self.b); self.assertEqual(self.client.get(self.url).status_code,403)
        self.client.force_login(self.a); self.client.post(self.url+'share/',{'username':'bob','role':'viewer'}); self.client.force_login(self.b); self.assertEqual(self.client.get(self.url).status_code,200); self.assertEqual(self.client.post(self.url,{'title':'x','content':'x'}).status_code,403)
    def test_save(self):
        self.client.force_login(self.a); self.client.post(self.url,{'title':'Updated','content':'<b>hello</b><script>alert(1)</script>'}); self.d.refresh_from_db(); self.assertEqual(self.d.title,'Updated'); self.assertIn('<b>hello</b>',self.d.content); self.assertNotIn('<script>',self.d.content)
    def test_import(self):
        self.client.force_login(self.a); self.assertEqual(self.client.post('/upload/',{'file':SimpleUploadedFile('notes.txt',b'Hello')}).status_code,302); self.assertTrue(Document.objects.filter(title='notes.txt').exists())
