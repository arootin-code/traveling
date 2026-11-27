from website.models import Posts
from rest_framework import serializers

class PostSerializer(serializers.ModelSerializer):
    class Meta:
        model = Posts
        fields = '__all__' # or we can give a list