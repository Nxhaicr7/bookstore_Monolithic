from django.contrib.auth.forms import UserCreationForm
from .models import Customer

class CustomerSignUpForm(UserCreationForm):
    class Meta:
        model = Customer
        fields = ('username', 'email',)