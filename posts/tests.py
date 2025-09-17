from django.test import TestCase

# Create your tests here.
import time
from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from django.contrib.auth.models import User
from rest_framework.authtoken.models import Token
from .models import Post, Category, Tag

class PostAPITest(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='testpassword')
        self.token = Token.objects.create(user=self.user)
        self.client.credentials(HTTP_AUTHORIZATION=f'Token {self.token.key}')
        self.category = Category.objects.create(name='Technology')
        self.tag1 = Tag.objects.create(name='Python')
        self.tag2 = Tag.objects.create(name='Django')
        self.post = Post.objects.create(
            author=self.user,
            title='Test Post',
            content='This is a test post content.',
            category=self.category,
        )
        self.post.tags.add(self.tag1, self.tag2)

    def test_v1_post_list(self):
        url = reverse('post-list-create', kwargs={'version': 'v1'})
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertNotIn('view_count', response.data[0])  # V1 should not have this field
        self.assertNotIn('category', response.data[0])

    def test_v2_post_list(self):
        url = reverse('post-list-create', kwargs={'version': 'v2'})
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertIn('view_count', response.data[0])
        self.assertIn('category', response.data[0])
        self.assertEqual(response.data[0]['view_count'], 0)
        

    def test_post_creation_rate_throttle(self):
        url = reverse('post-list-create', kwargs={'version': 'v2'})
        for i in range(5):
            data = {'title': f'Post {i+1}', 'content': 'Content'}
            response = self.client.post(url, data, format='json')
            self.assertEqual(response.status_code, status.HTTP_201_CREATED)


        data = {'title': 'Throttled Post', 'content': 'Content'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_429_TOO_MANY_REQUESTS)
        self.assertIn('Request was throttled', str(response.content))