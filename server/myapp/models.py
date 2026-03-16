from django.db import models


class User(models.Model):
    GENDER_CHOICES = (
        ('M', '男'),
        ('F', '女'),
    )
    ROLE_CHOICES = (
        ('0', '管理员'),
        ('1', '普通用户'),
    )
    STATUS_CHOICES = (
        ('0', '正常'),
        ('1', '封号'),
    )
    id = models.BigAutoField(primary_key=True)
    username = models.CharField(max_length=50, null=True)
    password = models.CharField(max_length=50, null=True)
    role = models.CharField(max_length=2, blank=True, null=True)
    status = models.CharField(max_length=1, choices=STATUS_CHOICES, default='0')
    nickname = models.CharField(blank=True, null=True, max_length=20)
    avatar = models.FileField(upload_to='avatar/', null=True)
    mobile = models.CharField(max_length=13, blank=True, null=True)
    email = models.CharField(max_length=50, blank=True, null=True)
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES, blank=True, null=True)
    description = models.TextField(max_length=200, null=True)
    create_time = models.DateTimeField(auto_now_add=True, null=True)
    score = models.IntegerField(default=0, blank=True, null=True)
    push_email = models.CharField(max_length=40, blank=True, null=True)
    push_switch = models.BooleanField(blank=True, null=True, default=False)
    admin_token = models.CharField(max_length=32, blank=True, null=True)
    token = models.CharField(max_length=32, blank=True, null=True)

    class Meta:
        db_table = "b_user"


class Tag(models.Model):
    id = models.BigAutoField(primary_key=True)
    title = models.CharField(max_length=100, blank=True, null=True)
    create_time = models.DateTimeField(auto_now_add=True, null=True)

    class Meta:
        db_table = "b_tag"


class Classification(models.Model):
    list_display = ("title", "id")
    id = models.BigAutoField(primary_key=True)
    title = models.CharField(max_length=100, blank=True, null=True)
    create_time = models.DateTimeField(auto_now_add=True, null=True)

    def __str__(self):
        return self.title

    class Meta:
        db_table = "b_classification"


class Thing(models.Model):
    STATUS_CHOICES = (
        ('0', '上架'),
        ('1', '下架'),
    )
    id = models.BigAutoField(primary_key=True)
    classification = models.ForeignKey(Classification, on_delete=models.CASCADE, blank=True, null=True,
                                       related_name='classification_thing')
    tag = models.ManyToManyField(Tag, blank=True)
    title = models.CharField(max_length=30, blank=True, null=True)
    property = models.CharField(max_length=30, blank=True, null=True)
    price = models.CharField(max_length=30, blank=True, null=True)
    remark = models.CharField(max_length=30, blank=True, null=True)
    cover = models.ImageField(upload_to='cover/', null=True)
    status = models.CharField(max_length=1, choices=STATUS_CHOICES, default='0')
    create_time = models.DateTimeField(auto_now_add=True, null=True)

    class Meta:
        db_table = "b_thing"


class Comment(models.Model):
    id = models.BigAutoField(primary_key=True)
    content = models.CharField(max_length=200, blank=True, null=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, related_name='user_comment')
    thing = models.ForeignKey(Thing, on_delete=models.CASCADE, null=True, related_name='thing_comment')
    comment_time = models.DateTimeField(auto_now_add=True, null=True)
    like_count = models.IntegerField(default=0)

    class Meta:
        db_table = "b_comment"


class Record(models.Model):
    id = models.BigAutoField(primary_key=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, related_name='user_record')
    thing = models.ForeignKey(Thing, on_delete=models.CASCADE, null=True, related_name='thing_record')
    title = models.CharField(max_length=100, blank=True, null=True)
    classification = models.ForeignKey(Classification, on_delete=models.CASCADE, null=True,
                                       related_name='classification')
    record_time = models.DateTimeField(auto_now_add=True, null=True)

    class Meta:
        db_table = "b_record"


class LoginLog(models.Model):
    id = models.BigAutoField(primary_key=True)
    username = models.CharField(max_length=50, blank=True, null=True)
    ip = models.CharField(max_length=100, blank=True, null=True)
    ua = models.CharField(max_length=200, blank=True, null=True)
    log_time = models.DateTimeField(auto_now_add=True, null=True)

    class Meta:
        db_table = "b_login_log"


class OpLog(models.Model):
    id = models.BigAutoField(primary_key=True)
    re_ip = models.CharField(max_length=100, blank=True, null=True)
    re_time = models.DateTimeField(auto_now_add=True, null=True)
    re_url = models.CharField(max_length=200, blank=True, null=True)
    re_method = models.CharField(max_length=10, blank=True, null=True)
    re_content = models.CharField(max_length=200, blank=True, null=True)
    access_time = models.CharField(max_length=10, blank=True, null=True)

    class Meta:
        db_table = "b_op_log"


class ErrorLog(models.Model):
    id = models.BigAutoField(primary_key=True)
    ip = models.CharField(max_length=100, blank=True, null=True)
    url = models.CharField(max_length=200, blank=True, null=True)
    method = models.CharField(max_length=10, blank=True, null=True)
    content = models.CharField(max_length=200, blank=True, null=True)
    log_time = models.DateTimeField(auto_now_add=True, null=True)

    class Meta:
        db_table = "b_error_log"


class Banner(models.Model):
    id = models.BigAutoField(primary_key=True)
    image = models.ImageField(upload_to='banner/', null=True)
    thing = models.ForeignKey(Thing, on_delete=models.CASCADE, null=True, related_name='thing_banner')
    create_time = models.DateTimeField(auto_now_add=True, null=True)

    class Meta:
        db_table = "b_banner"


class Ad(models.Model):
    id = models.BigAutoField(primary_key=True)
    image = models.ImageField(upload_to='ad/', null=True)
    link = models.CharField(max_length=500, blank=True, null=True)
    create_time = models.DateTimeField(auto_now_add=True, null=True)

    class Meta:
        db_table = "b_ad"


class Notice(models.Model):
    id = models.BigAutoField(primary_key=True)
    title = models.CharField(max_length=100, blank=True, null=True)
    content = models.CharField(max_length=1000, blank=True, null=True)
    create_time = models.DateTimeField(auto_now_add=True, null=True)

    class Meta:
        db_table = "b_notice"


class Address(models.Model):
    id = models.BigAutoField(primary_key=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, related_name='user_address')
    name = models.CharField(max_length=100, blank=True, null=True)
    mobile = models.CharField(max_length=30, blank=True, null=True)
    desc = models.CharField(max_length=300, blank=True, null=True)
    default = models.BooleanField(blank=True, null=True, default=False)  # 是否默认地址
    create_time = models.DateTimeField(auto_now_add=True, null=True)

    class Meta:
        db_table = "b_address"

# ========== 毕业设计新增：农产品物流核心模型 ==========
from django.db import models
from django.contrib.auth.models import User  # 关联Django默认用户表，实现三方角色
from django.utils import timezone

# 1. 农产品品类模型（适配易腐/冷藏/常温特性，毕设亮点）
class AgriCategory(models.Model):
    name = models.CharField(max_length=50, verbose_name="农产品品类")
    # 农产品专属存储属性，区别于普通商品
    STORAGE_TYPE = (
        ("normal", "常温"),
        ("cold", "冷藏"),
        ("perishable", "易腐")
    )
    storage_type = models.CharField(max_length=20, choices=STORAGE_TYPE, default="normal", verbose_name="存储属性")
    create_time = models.DateTimeField(auto_now_add=True, verbose_name="创建时间")

    class Meta:
        verbose_name = "农产品品类"
        verbose_name_plural = "农产品品类"

    def __str__(self):
        return f"{self.name}（{self.get_storage_type_display()}）"

# 2. 农产品信息模型（毕设核心实体）
class AgriProduct(models.Model):
    name = models.CharField(max_length=100, verbose_name="农产品名称")
    category = models.ForeignKey(AgriCategory, on_delete=models.CASCADE, verbose_name="所属品类")
    weight = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="重量(kg)")
    origin = models.CharField(max_length=100, verbose_name="产地")  # 农产品专属字段
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="单价(元/kg)")
    create_time = models.DateTimeField(auto_now_add=True, verbose_name="创建时间")

    class Meta:
        verbose_name = "农产品"
        verbose_name_plural = "农产品"

    def __str__(self):
        return f"{self.name}（{self.origin}）"


from django.db import models
from django.contrib.auth.models import User
from datetime import datetime, timedelta  # 新增导入时间模块

# ...（AgriCategory、AgriProduct 模型保持不变）...

class LogisticsOrder(models.Model):
    # 1. 补充异常状态选项
    STATUS_CHOICES = (
        ("created", "待揽收"),
        ("picked", "已揽收"),
        ("transit", "运输中"),
        ("signed", "已签收"),
        ("exception", "异常件（易腐/超时）"),  # 新增：异常状态
    )
    order_no = models.CharField(max_length=30, unique=True, verbose_name="订单号")
    quantity = models.IntegerField(verbose_name="数量")
    total_price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="总价")
    sender_addr = models.CharField(max_length=255, verbose_name="寄件地址")
    receiver_addr = models.CharField(max_length=255, verbose_name="收件地址")
    receiver_phone = models.CharField(max_length=11, verbose_name="收件电话")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="created", verbose_name="订单状态")
    create_time = models.DateTimeField(auto_now_add=True, verbose_name="创建时间")
    customer = models.ForeignKey(User, on_delete=models.CASCADE, related_name="customer_orders", verbose_name="下单客户")
    operator = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL, related_name="operator_orders", verbose_name="物流员")
    product = models.ForeignKey(AgriProduct, on_delete=models.CASCADE, verbose_name="关联农产品")

    # 2. 新增：判断是否为异常订单（易腐品超过24小时未签收）
    def is_exception(self):
        if self.product.category.storage_type == "perishable":
            # 计算时间差（去掉时区，避免报错）
            create_time_naive = self.create_time.replace(tzinfo=None)
            time_diff = datetime.now() - create_time_naive
            if time_diff > timedelta(hours=24) and self.status != "signed":
                self.status = "exception"
                self.save()
        return self.status == "exception"

    def __str__(self):
        return self.order_no

    class Meta:
        verbose_name = "物流订单"
        verbose_name_plural = "物流订单"

# 4. 物流轨迹模型（毕设核心功能：轨迹实时追踪）
class LogisticsTrace(models.Model):
    order = models.ForeignKey(LogisticsOrder, on_delete=models.CASCADE, related_name="traces", verbose_name="关联订单")
    node = models.CharField(max_length=100, verbose_name="物流节点")  # 如：XX仓库揽收、XX中转站中转
    location = models.CharField(max_length=100, verbose_name="当前位置")
    remark = models.CharField(max_length=255, blank=True, null=True, verbose_name="备注")
    create_time = models.DateTimeField(auto_now_add=True, verbose_name="记录时间")

    class Meta:
        verbose_name = "物流轨迹"
        verbose_name_plural = "物流轨迹"
        ordering = ["create_time"]  # 按时间正序展示轨迹

    def __str__(self):
        return f"{self.order.order_no} - {self.node}（{self.create_time.strftime('%Y-%m-%d %H:%M')}）"