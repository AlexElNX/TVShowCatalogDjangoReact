from django.db import models

class TvShow(models.Model):
    title = models.CharField(max_length=100)
    genre = models.CharField(max_length=50)
    premiere = models.DateField(null=True, blank=True)
    showrunner = models.CharField(max_length=100, blank=True, default="")
    description = models.TextField(blank=True, default="")
    poster = models.TextField(blank=True, default="")

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "genre": self.genre,
            "premiere": self.premiere.isoformat() if self.premiere else None,
            "showrunner": self.showrunner,
            "description": self.description,
            "poster": self.poster,
        }