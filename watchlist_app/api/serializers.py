from rest_framework import serializers

from watchlist_app.models import WatchList, StreamPlatform, Review

class ReviewSerializer(serializers.ModelSerializer):
    review_user = serializers.StringRelatedField(read_only=True)
    
    class Meta:
        model = Review
        fields = "__all__"
        
        # exclude = ('watchlist',)
        # fields = ['id', 'review_user', 'rating', 'description', 'active']
        # read_only_fields = ['review_user']

class WatchListSerializer(serializers.ModelSerializer):
    reviews = ReviewSerializer(many=True, read_only=True)

    class Meta:
        model = WatchList
        fields = "__all__"


# serializer for StreamPlatform model : Serializer relationship with WatchList model using nested serialization

class StreamPlatformSerializer(serializers.ModelSerializer):
    watchlist = WatchListSerializer(many=True, read_only=True)
    
    # Serializer relation
    # watchlist = serializers.StringRelatedField(many=True)
    
    
    # primary key relation
    #watchlist = serializers.PrimaryKeyRelatedField(many=True, read_only=True)
    
    
    # hyperlinked relation
    #watchlist = serializers.HyperlinkedRelatedField(many=True, read_only=True, view_name='watchlist_details')
    
    
    
    
    class Meta:
        model = StreamPlatform
        fields = "__all__"



        
        
       # fields = ['id', 'name', 'description']
       # exclude = ['active']
       
    # def get_len_name(self, object):
    #     length = len(object.name)
    #     return length
    
    # def validate(self, data):
    #     if data['name'] == data['description']:
    #         raise serializers.ValidationError("Name and description should not be the same")
    #     else:
    #         return data
        
        
    # def validate_name(self, value):
    #     if len(value) < 2:
    #         raise serializers.ValidationError("Name is too short")
    #     else:
    #         return value
        
            





# def name_length(value):
#     if len(value) < 2:
#         raise serializers.ValidationError("Name is too short")
#     else:
#         return value

# class MovieSerializer(serializers.Serializer):
#     id = serializers.IntegerField(read_only=True)
#     name = serializers.CharField(max_length=50, validators=[name_length])
#     description = serializers.CharField(max_length=200)
#     active = serializers.BooleanField()
    
#     def create(self, validated_data):
#         return Movie.objects.create(**validated_data)
    
#     def update(self, instance, validated_data):
#         instance.name = validated_data.get('name', instance.name)
#         instance.description = validated_data.get('description', instance.description)
#         instance.active = validated_data.get('active', instance.active)
#         instance.save()
#         return instance
    
#     # Object level validation
#     def validate(self, data):
#         name = data.get('name', getattr(self.instance, 'name', None))
#         description = data.get('description', getattr(self.instance, 'description', None))
#         if name is not None and name == description:
#             raise serializers.ValidationError("Name and description should not be the same")
#         return data

    # Field level validation for name field
    # def validate_name(self, value):
    #     if len(value) < 2: 
    #         raise serializers.ValidationError("Name is too short")
    #     else:
    #         return value
    
        