from django.db import models

class Movie(models.Model):
    CATEGORY_CHOICES = [
        ('Trending', 'Trending'),
        ('Top Rated', 'Top Rated'),
        ('New Release', 'New Release'),
        ('Action', 'Action'),
        ('Drama', 'Drama'),
        ('Comedy', 'Comedy'),
    ]

    title = models.CharField(max_length=200)
    description = models.TextField()
    poster = models.ImageField(upload_to='posters/')
    video = models.FileField(upload_to='videos/', blank=True, null=True)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)

    def __str__(self):
        return self.title
