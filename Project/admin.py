from django.contrib import admin

from Project.models import *

# Register your models here.
admin.site.register(Post)
admin.site.register(PostComment)
admin.site.register(PostLink)
admin.site.register(PostCategory)
