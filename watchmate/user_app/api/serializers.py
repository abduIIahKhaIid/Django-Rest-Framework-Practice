from rest_framework import serializers
from django.contrib.auth.models import User
from rest_framework.authtoken.models import Token
from rest_framework_simplejwt.tokens import RefreshToken




class RegistrationSerializer(serializers.ModelSerializer):
    password2 = serializers.CharField(write_only=True)
    token = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = User
        fields = ('username', 'email', 'password', 'password2', 'token')
        extra_kwargs = {
            'password': {'write_only': True}
        }

    def create(self, validated_data):
        password2 = validated_data.pop('password2')

        if validated_data['password'] != password2:
            raise serializers.ValidationError({"password": "Passwords do not match."})

        if User.objects.filter(email=validated_data['email']).exists():
            raise serializers.ValidationError({"email": "Email is already in use."})

        user = User.objects.create_user(**validated_data)

        # Create token once
        # Token.objects.get_or_create(user=user)

        return user
    
        

    def get_token(self, obj):
        token, _ = Token.objects.get_or_create(user=obj)
        return token.key
        
        # refresh = RefreshToken.for_user(obj)

        # return {
        #     'refresh': str(refresh),
        #     'access': str(refresh.access_token),
        # }
