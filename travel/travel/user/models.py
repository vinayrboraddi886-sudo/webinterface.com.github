from Django.db import models


class userlogin(models.Model):
     username = models.CharField(max_length=40)
     password = models.CharField(max_length=20)
     utype = models.CharField(max_length=100)


class tourpackagedetails(models.Model):
     packagename = models.CharField(max_length=40)
     price = models.CharField(max_length=40)


class destinationdetails(models.Model):
     name = models.CharField(max_length=40)
     photo = models.FileField(upload_to='documents/')
     special_request = models.CharField(max_length=40)


class bookingdettails(models.Model):
     name = models.CharField(max_length=40)
     email = models.CharField(max_length=40)
     destination = models.CharField(max_length=40)
     date = models.CharField(max_length=40)
     special_request = models.CharField(max_length=40)


class review(models.Model):
     name = models.CharField(max_length=40)
     details = models.CharField(max_length=40)
     given_date = models.CharField(max_length=40)

