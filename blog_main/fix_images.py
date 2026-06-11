#!/usr/bin/env python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'blog_main.settings')
django.setup()

from myapp.models import Blog

# Update all blog posts to remove 'uploads/' prefix from featured_image
for blog in Blog.objects.all():
    if blog.featured_image and blog.featured_image.name.startswith('uploads/'):
        # Remove the 'uploads/' prefix
        blog.featured_image.name = blog.featured_image.name.replace('uploads/', '', 1)
        blog.save()
        print(f"Updated {blog.title}: {blog.featured_image}")

print("\nAll done!")
