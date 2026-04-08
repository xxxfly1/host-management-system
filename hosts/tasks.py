from celery import shared_task
from django.utils import timezone
from datetime import datetime
import secrets
import string
from .models import Host, City, IDC, HostDailyStatistic
from .utils import encrypt_password

def generate_random_password(length=20):
    alphabet = string.ascii_letters + string.digits + "!@#$%^&*"
    return ''.join(secrets.choice(alphabet) for _ in range(length))

@shared_task
def change_all_host_passwords():
    """每隔8小时修改所有主机的root密码并加密记录"""
    for host in Host.objects.all():
        new_password = generate_random_password()
        # 实际生产环境此处应通过SSH修改远程主机密码，此处模拟
        print(f"模拟: 修改主机 {host.hostname}({host.ip}) 的root密码为 {new_password}")
        host.set_password(new_password)
        host.last_password_change = timezone.now()
        host.save()
    return f"已更新 {Host.objects.count()} 台主机的密码"

@shared_task
def daily_host_statistics():
    """每天00:00按城市和机房统计主机数量并写入数据库"""
    today = timezone.now().date()
    # 清空当天的旧统计（如果有）
    HostDailyStatistic.objects.filter(date=today).delete()
    # 按城市+机房分组统计
    from django.db.models import Count
    stats = Host.objects.values('idc__city', 'idc').annotate(total=Count('id'))
    for stat in stats:
        city_id = stat['idc__city']
        idc_id = stat['idc']
        if city_id and idc_id:
            HostDailyStatistic.objects.create(
                date=today,
                city_id=city_id,
                idc_id=idc_id,
                host_count=stat['total']
            )
    return f"已统计 {stats.count()} 个机房的当日主机数量"