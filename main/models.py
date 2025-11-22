from django.db import models


class Menu(models.Model):
    name = models.CharField(max_length=50, verbose_name='Название меню')

    class Meta:
        verbose_name = 'Список меню'
        verbose_name_plural = 'Список меню'

    def __str__(self):
        return f"{self.name}"


class MenuItem(models.Model):
    name = models.ForeignKey('Menu', on_delete=models.CASCADE, null=False, blank=False, verbose_name='Название меню')
    title = models.CharField(max_length=100, verbose_name='Заголовок пункта')
    url = models.CharField(max_length=200, blank=True, verbose_name='URL' )
    parent = models.ForeignKey('self', on_delete=models.CASCADE, 
                              null=True, blank=True, 
                              related_name='children',
                              verbose_name='Родительский пункт')
    
    class Meta:
        verbose_name = 'Пункт меню'
        verbose_name_plural = 'Пункты меню'
    
    def __str__(self):
        return f"{self.name} - {self.title}"
    

    def save(self, *args, **kwargs):
        self.url= self.title
        super().save(*args, **kwargs)
    


    def get_url(self):
        """Возвращает URL для пункта меню"""
        menu_name = self.name.name
        return f"/{menu_name}/{self.url}/"
    
