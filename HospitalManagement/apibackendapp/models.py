from django.db import models


class City(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Specialization(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Doctor(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    experience = models.IntegerField()

    specializations = models.ManyToManyField(
        Specialization,related_name="doctors"
    )

    patients = models.ManyToManyField(
        "Patient",related_name="doctors"
    )

    def __str__(self):
        return self.name


class Patient(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    gender = models.CharField(max_length=20)
    phone = models.CharField(max_length=15)

    city = models.ForeignKey(
        City,on_delete=models.CASCADE,related_name="patients"
    )

    def __str__(self):
        return self.name