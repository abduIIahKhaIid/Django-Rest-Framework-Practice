from rest_framework import serializers
from ..models import WatchList, StreamPlatform, Review




# def title_length(value):
#     if len(value) < 2:
#         raise serializers.ValidationError("Title must be at least 2 characters long.")
    
    
# class MovieSerializer(serializers.ModelSerializer):
#     len_name = serializers.SerializerMethodField()
#     class Meta:
#         model = Movie
#         fields = '__all__'
#         # exclude = ['active']
#         # fileds = ['id', 'title', 'description']

#     def validate_title(self, value):
#             if len(value) < 2:
#                 raise serializers.ValidationError("Title must be at least 2 characters long.")
#             return value
        
#     def get_len_name(self, object):
#             return len(object.title)

# # class MovieSerializer(serializers.Serializer):
# #     id = serializers.IntegerField(read_only=True)
# #     title = serializers.CharField(validators=[title_length])
# #     description = serializers.CharField()
# #     active = serializers.BooleanField()
    
    
# #     def create(self, validated_data):
# #         return Movie.objects.create(**validated_data)
    
# #     def update(self, instance, validated_data):
# #         instance.title = validated_data.get('title', instance.title)
# #         instance.description = validated_data.get('description', instance.description)
# #         instance.active = validated_data.get('active', instance.active)
# #         instance.save()
# #         return instance
    
# #     # def validate_title(self, value):
# #     #     if len(value) < 2:
# #     #         raise serializers.ValidationError("Title must be at least 2 characters long.")
# #     #     return value
    
# #     def validate(self, data):
# #         if data['title'] == data['description']:
# #             raise serializers.ValidationError("Title and Description must be different.")
# #         return data


class ReviewSerializer(serializers.ModelSerializer):
    review_user = serializers.StringRelatedField(read_only=True)
    class Meta:
        model = Review
        # fields = '__all__'
        exclude = ('watchlist',)

class WatchListSerializer(serializers.ModelSerializer):
    # reviews = ReviewSerializer(many=True, read_only=True)
    platform = serializers.CharField(source='platform.name')
    class Meta:
        model = WatchList
        fields = '__all__'
        
class StreamPlatformSerializer(serializers.ModelSerializer):
    watchlists = WatchListSerializer(many=True, read_only=True)
    # watchlists = serializers.HyperlinkedRelatedField(
    #     many=True,
    #     read_only=True,
    #     view_name='streamplatform_detail'
    # )
    class Meta:
        model = StreamPlatform
        fields = '__all__'

