from rest_framework import serializers
from .models import Post, Category, Tag

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ('id', 'name')

class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = ('id', 'name')

class PostSerializerV1(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = ('id', 'title', 'content', 'author', 'created_at')
        read_only_fields = ('author', 'created_at')

class PostSerializerV2(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    tags = TagSerializer(many=True, read_only=True)

    class Meta:
        model = Post
        fields = ('id', 'title', 'content', 'category', 'tags', 'view_count', 'author', 'created_at', 'updated_at')
        read_only_fields = ('author', 'view_count', 'created_at', 'updated_at')


class PostSerializerV2(serializers.ModelSerializer):
    category_id = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(), source='category', write_only=True, required=False
    )
    tag_ids = serializers.PrimaryKeyRelatedField(
        queryset=Tag.objects.all(), many=True, source='tags', write_only=True, required=False
    )
    category = serializers.StringRelatedField()
    tags = serializers.StringRelatedField(many=True) 

    class Meta:
        model = Post
        fields = ('id', 'title', 'content', 'category_id', 'tag_ids', 'category', 'tags', 'view_count', 'author', 'created_at', 'updated_at')
        read_only_fields = ('author', 'view_count', 'created_at', 'updated_at')