from rest_framework import serializers
from .models import User
# from django.core.exceptions import ValidationError
# from django.utils.encoding import smart_str, force_bytes, DjangoUnicodeDecodeError
# from django.utils.http import urlsafe_base64_decode, urlsafe_base64_encode
# from django.contrib.auth.tokens import PasswordResetTokenGenerator


class UserRegistrationSerializer(serializers.ModelSerializer):
    password2 = serializers.CharField(
        style={'input_type': 'password'},
        write_only=True
    )

    class Meta:
        model = User
        fields = ['email', 'username', 'role', 'password', 'password2']
        extra_kwargs = {
            'password': {'write_only': True}
        }


    def validate_role(self, value):
        if value not in ['restaurant', 'ngo']:
            raise serializers.ValidationError("Invalid role")
        return value

    def validate(self, data): 
        if data.get('password') != data.get('password2'):
            raise serializers.ValidationError('Password Mismatch')
        return data
    

    def create(self, validated_data):  
        validated_data.pop('password2')
        return User.objects.create_user(**validated_data)
    


class UserLoginSerializer(serializers.ModelSerializer):
    email = serializers.EmailField()
    password = serializers.CharField(style={'input_type':'password'}, write_only=True)
    class Meta:
        model = User
        fields = ['email','password']



class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email']



# class UserChangePasswordSerializer(serializers.Serializer):

#     password = serializers.CharField(max_length=255, style={'input_type':'password'}, write_only=True)
#     password2 = serializers.CharField(max_length=255, style={'input_type':'password'}, write_only=True)
#     class Meta:
#         fields = [ 'password', 'password2']

    
#     def validate(self, data):
#         password = data.get('password')
#         password2 = data.get('password2')
#         user = self.context.get('user')
#         if password != password2:
#             raise serializers.ValidationError("Password Mismatch")
#         user.set_password(password)
#         user.save()
#         return data


# class SendPasswordResetEmailSerializer(serializers.Serializer):
#     email = serializers.EmailField(max_length=255)

#     class Meta:
#         fields = ['email']

    
#     def validate(self, data):
#         email = data.get('email')
#         if User.objects.filter(email=email).exists():
#             user = User.objects.get(email=email)
#             uid = urlsafe_base64_encode(force_bytes(user.id))
#             print('encode id', uid)
#             token = PasswordResetTokenGenerator().make_token(user)
#             print('reset token: ', token)
#             link = 'http://127.0.0.1:8000/api/user/email_resetpassword/' +uid+ '/' +token+ '/'
#             print('link: ', link)

#             body = 'Click on the link to reset your password' + link
#             data = {

#                 'subject' : "Reset Your password",
#                 'body': body,
#                 'to_email': user.email
#             }
#             Util.send_email(data)

#             return data
#         else:
#             raise ValidationError('You are not registered')
     

       
# class UserPasswordResetSerializer(serializers.Serializer):

#     password = serializers.CharField(max_length=255, style={'input_type':'password'}, write_only=True)
#     password2 = serializers.CharField(max_length=255, style={'input_type':'password'}, write_only=True)
#     class Meta:
#         fields = [ 'password', 'password2']

    
#     def validate(self, data):

#         try: 
#             password = data.get('password')
#             password2 = data.get('password2')
#             uid = self.context.get('uid')
#             token = self.context.get('token')
#             if password != password2:
#                 raise serializers.ValidationError("Password Mismatch")
            
#             id = smart_str(urlsafe_base64_decode(uid))
#             user = User.objects.get(id=id)
#             if not PasswordResetTokenGenerator().check_token(user, token):
#                 raise ValidationError('Token is not valid or expired')
#             user.set_password(password)
#             user.save()
#             return data
        
#         except DjangoUnicodeDecodeError as identifier:
#             PasswordResetTokenGenerator().check_token(user,token)
#             raise ValidationError('Token is not valid or expired')