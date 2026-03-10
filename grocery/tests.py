from django.test import TestCase
from django.urls import reverse
from .models import Note

class NotesAppTests(TestCase):
    def setUp(self):
        self.create_url = reverse('grocery:index')

    def test_notes_can_be_created(self):
        data = {
            'title': 'Test Note',
            'description': 'This is a valid note description.'
        }
        response = self.client.post(self.create_url, data)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Note.objects.count(), 1)
        note = Note.objects.first()
        self.assertEqual(note.title, data['title'])
        self.assertEqual(note.description, data['description'])

    def test_error_occurs_if_description_is_less_than_10_chars_long(self):
        data = {
            'title': 'Short Desc',
            'description': 'Too short'
        }
        response = self.client.post(self.create_url, data)
        self.assertEqual(response.status_code, 200) 
        self.assertContains(response, 'Description must be at least 10 characters long.')
        self.assertEqual(Note.objects.count(), 0)