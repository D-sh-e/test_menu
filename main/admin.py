from django.contrib import admin


from main.models import Menu, MenuItem

@admin.register(Menu)
class MenuAdmin(admin.ModelAdmin):

    list_display = ["name"]

@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):

    list_display = ["title","parent","name"]
    readonly_fields = ['url']
