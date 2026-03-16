from django.contrib import admin
from django.contrib.auth.models import Group, User
# 修正导入路径：直接从 .models 导入
from .models import AgriCategory, AgriProduct, LogisticsOrder, LogisticsTrace
# 新增：DRF 所需模块
from rest_framework import viewsets
from .serializers import AgriProductSerializer, LogisticsOrderSerializer, LogisticsTraceSerializer

# ========== 保留你原有的 admin 注册逻辑 ==========
# 注释掉重复的 Group 注册（Django 已默认注册）
# admin.site.register(Group)
admin.site.register(AgriCategory)
admin.site.register(AgriProduct)
admin.site.register(LogisticsOrder)
admin.site.register(LogisticsTrace)

# ========== 保留你原有的角色创建函数 ==========
def create_roles():
    Group.objects.get_or_create(name="管理员")
    Group.objects.get_or_create(name="物流员")
    Group.objects.get_or_create(name="客户")

create_roles()

# ========== 新增：API 接口所需的视图集 ==========
# 农产品视图集（对应 /api/agriproduct/）
class AgriProductViewSet(viewsets.ModelViewSet):
    queryset = AgriProduct.objects.all()
    serializer_class = AgriProductSerializer

# 物流订单视图集（对应 /api/logisticsorder/）
class LogisticsOrderViewSet(viewsets.ModelViewSet):
    queryset = LogisticsOrder.objects.all()
    serializer_class = LogisticsOrderSerializer

# 物流轨迹视图集（对应 /api/logisticstrace/）
class LogisticsTraceViewSet(viewsets.ModelViewSet):
    queryset = LogisticsTrace.objects.all()
    serializer_class = LogisticsTraceSerializer