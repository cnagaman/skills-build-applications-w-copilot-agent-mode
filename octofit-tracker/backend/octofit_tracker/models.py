from djongo import models

class User(models.Model):
	_id = models.ObjectIdField(primary_key=True, editable=False)
	name = models.CharField(max_length=100)
	email = models.EmailField(unique=True)
	team = models.CharField(max_length=50)
	def __str__(self):
		return self.name

class Team(models.Model):
	_id = models.ObjectIdField(primary_key=True, editable=False)
	name = models.CharField(max_length=50, unique=True)
	members = models.JSONField(default=list)  # list of emails
	def __str__(self):
		return self.name

class Activity(models.Model):
	_id = models.ObjectIdField(primary_key=True, editable=False)
	user = models.EmailField()
	type = models.CharField(max_length=50)
	distance = models.FloatField()
	duration = models.IntegerField()
	def __str__(self):
		return f"{self.user} - {self.type}"

class Leaderboard(models.Model):
	_id = models.ObjectIdField(primary_key=True, editable=False)
	team = models.CharField(max_length=50)
	points = models.IntegerField()
	def __str__(self):
		return f"{self.team}: {self.points}"

class Workout(models.Model):
	_id = models.ObjectIdField(primary_key=True, editable=False)
	user = models.EmailField()
	workout = models.CharField(max_length=50)
	reps = models.IntegerField()
	def __str__(self):
		return f"{self.user} - {self.workout}"
