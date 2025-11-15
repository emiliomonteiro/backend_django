from django.db import models

class Rating(models.Model):
    source = models.CharField(max_length=100)
    value = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.source}: {self.value}"


class Movie(models.Model):
    title = models.CharField(max_length=255)
    year = models.CharField(max_length=10)
    rated = models.CharField(max_length=20)
    released = models.CharField(max_length=50)
    runtime = models.CharField(max_length=50)
    genre = models.CharField(max_length=255)
    director = models.CharField(max_length=255)
    writer = models.CharField(max_length=255)
    actors = models.CharField(max_length=255)
    plot = models.TextField()
    language = models.CharField(max_length=100)
    country = models.CharField(max_length=100)
    awards = models.CharField(max_length=255)
    poster = models.URLField()
    
    metascore = models.CharField(max_length=20)
    imdb_rating = models.CharField(max_length=10)
    imdb_votes = models.CharField(max_length=20)
    imdb_id = models.CharField(max_length=20, unique=True)
    type = models.CharField(max_length=20)
    dvd = models.CharField(max_length=50)
    box_office = models.CharField(max_length=50)
    production = models.CharField(max_length=100)
    website = models.CharField(max_length=100)
    
    # Relacionamento Many-to-One com Rating
    # (um movie tem vários ratings)
    
    def __str__(self):
        return self.title
