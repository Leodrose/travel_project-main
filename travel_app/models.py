from django.db import models
from django.conf import settings


class Package(models.Model):
    name = models.CharField('名称', max_length=200)
    destination = models.CharField('目的地', max_length=200)
    itinerary = models.TextField('具体路线', blank=True, help_text='每日行程安排')
    original_price = models.DecimalField('原价', max_digits=10, decimal_places=2)
    discount_price = models.DecimalField('优惠价', max_digits=10, decimal_places=2, null=True, blank=True)
    duration = models.CharField('天数', max_length=50, help_text='例如：5天4晚')
    description = models.TextField('描述', blank=True)
    image = models.ImageField('图片', upload_to='packages/')
    rating = models.DecimalField('评分', max_digits=2, decimal_places=1, default=5.0)
    review_count = models.IntegerField('评价数', default=0)
    created_at = models.DateTimeField('创建时间', auto_now_add=True)

    class Meta:
        verbose_name = '旅游套餐'
        verbose_name_plural = '旅游套餐'
        ordering = ['-created_at']

    def __str__(self):
        return self.name


class Booking(models.Model):
    STATUS_CHOICES = [
        ('pending', '待确认'),
        ('confirmed', '已确认'),
        ('cancelled', '已取消'),
    ]
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, verbose_name='用户')
    package = models.ForeignKey(Package, on_delete=models.CASCADE, verbose_name='套餐')
    num_people = models.IntegerField('出行人数', default=1)
    total_price = models.DecimalField('总价', max_digits=10, decimal_places=2, blank=True, null=True)
    contact_name = models.CharField('联系人', max_length=100)
    contact_phone = models.CharField('联系电话', max_length=20)
    travel_date = models.DateField('出行日期')
    status = models.CharField('状态', max_length=20, choices=STATUS_CHOICES, default='pending')
    note = models.TextField('备注', blank=True)
    created_at = models.DateTimeField('预订时间', auto_now_add=True)

    class Meta:
        verbose_name = '预订记录'
        verbose_name_plural = '预订记录'
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.user.username} - {self.package.name}'
