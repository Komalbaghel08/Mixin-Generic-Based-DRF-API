from app.models import Student
from rest_framework import serializers




class StudentSerializer(serializers.ModelSerializer):
    '''
    humne yha serializers.Serializer use kiya hai islye hume create() or update() method likhne ki need nhi hai..
    Ager hum serializers.Serializer use kerte tbh hume jarurat thi
    '''
    class Meta:
        model = Student
        fields = '__all__'