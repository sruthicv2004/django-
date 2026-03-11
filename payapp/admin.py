from django.contrib import admin
from .models import Course, Payment


admin.site.register(Payment)

admin.site.register(Course)

# username:payadmin
# email: admin@pay.com
# password:pay123