from django.db import models


class Notes(models.model):
    title=models.CharField(max_length=100)
    content=models.TextField()

    def __str__(self):
        return self.title
    