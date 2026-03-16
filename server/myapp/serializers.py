from rest_framework import serializers
from django.contrib.auth.models import User
# 导入你原项目的所有Model
from .models import (
    AgriCategory, AgriProduct, LogisticsOrder, LogisticsTrace,
    ErrorLog, LoginLog, OpLog, Thing, Comment, Classification,
    Tag, Record, Banner, Ad, Notice
)

# ========== 原有系统基础 ModelSerializer ==========
class ErrorLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = ErrorLog
        fields = '__all__'

class LoginLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = LoginLog
        fields = '__all__'

class OpLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = OpLog
        fields = '__all__'

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = '__all__'

class ThingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Thing
        fields = '__all__'

# 补充：原项目可能需要的 UpdateThingSerializer
class UpdateThingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Thing
        fields = '__all__'

class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = '__all__'

class ClassificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Classification
        fields = '__all__'

class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = '__all__'

class RecordSerializer(serializers.ModelSerializer):
    class Meta:
        model = Record
        fields = '__all__'

class BannerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Banner
        fields = '__all__'

class AdSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ad
        fields = '__all__'

class NoticeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Notice
        fields = '__all__'

# ========== 我们新增的农产品物流序列化器 ==========
class AgriCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = AgriCategory
        fields = '__all__'

class AgriProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = AgriProduct
        fields = '__all__'

class LogisticsOrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = LogisticsOrder
        fields = '__all__'

class LogisticsTraceSerializer(serializers.ModelSerializer):
    class Meta:
        model = LogisticsTrace
        fields = '__all__'