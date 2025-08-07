from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse

class Recipe(models.Model):
    name = models.CharField(max_length=200)
    ingredients = models.TextField()
    servings = models.IntegerField()
    prep_time = models.IntegerField(help_text="Preparation time in minutes")
    steps = models.TextField()
    nutritional_value = models.TextField(blank=True)
    image = models.ImageField(upload_to='recipes/', blank=True, null=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='recipes')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('recipe_detail', kwargs={'pk': self.pk})