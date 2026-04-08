from django.db import models
from .utils import encrypt_password, decrypt_password
from django.utils import timezone

class City(models.Model):
    name = models.CharField(max_length=50, unique=True)
    code = models.CharField(max_length=20, unique=True)

    def __str__(self):
        return self.name

class IDC(models.Model):
    name = models.CharField(max_length=100)
    city = models.ForeignKey(City, on_delete=models.CASCADE, related_name='idcs')
    address = models.TextField(blank=True)

    def __str__(self):
        return f"{self.name} ({self.city.name})"

class Host(models.Model):
    hostname = models.CharField(max_length=100, unique=True)
    ip = models.GenericIPAddressField(unique=True)
    idc = models.ForeignKey(IDC, on_delete=models.CASCADE, related_name='hosts')
    root_password_encrypted = models.BinaryField()   # 加密后的密码
    last_password_change = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def set_password(self, raw_password: str):
        """加密并存储密码"""
        self.root_password_encrypted = encrypt_password(raw_password)

    def get_password(self) -> str:
        """解密获取明文密码（通常仅用于内部任务）"""
        return decrypt_password(self.root_password_encrypted)

    def __str__(self):
        return self.hostname

class HostDailyStatistic(models.Model):
    date = models.DateField()
    city = models.ForeignKey(City, on_delete=models.CASCADE)
    idc = models.ForeignKey(IDC, on_delete=models.CASCADE)
    host_count = models.PositiveIntegerField()

    class Meta:
        unique_together = ('date', 'city', 'idc')

    def __str__(self):
        return f"{self.date} {self.city.name}/{self.idc.name}: {self.host_count}"