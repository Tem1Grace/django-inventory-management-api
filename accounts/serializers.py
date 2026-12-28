from rest_framework import serializers
from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password

User = get_user_model()

class RegistrationSerializer(serializers.ModelSerializer):

    password = serializers.CharField(
        write_only = True,
        validators = [validate_password]
    )

    class Meta:
        model = User

        fields = [
            'username',
            'email',
            'first_name',
            'last_name',
            'password',
        ]

    def validate_email(self, value):

        if User.objects.filter(email__iexact=value).exists():
            raise serializers.ValidationError(
                'A user with this email already exists'
            )

        return value

    def create(self, validated_data):

        user = User.objects.create_user(
            **validated_data
        )

        return user

class PasswordChangeSerializer(serializers.Serializer):
    old_password = serializers.CharField(
        write_only = True
    )

    new_password = serializers.CharField(
        write_only = True,
        validators = [validate_password]
    )

    def validate_password(self, value):

        user = self.context['request'].user

        if not user.check_password(value):
            raise serializers.ValidationError(
                'Your old password is incorrect'
            )
        
        return value

class PasswordResetConfirmSerializer(serializers.Serializer):

    uid = serializers.CharField()
    token = serializers.CharField()
    new_password = serializers.CharField(
        write_only = True,
        validators = [validate_password]
    )