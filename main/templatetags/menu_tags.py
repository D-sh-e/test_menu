from django import template
from main.models import MenuItem
from django.utils.safestring import mark_safe

register = template.Library()

@register.simple_tag(takes_context=True)
def draw_menu(context, menu_name):
    try:
        menu_items = MenuItem.objects.filter(
            name__name=menu_name, 
            parent__isnull=True
        ).prefetch_related('children__children__children')
        
        if not menu_items.exists():
            return mark_safe("<p>Меню не найдено</p>")
        
        request = context['request']
        current_path = request.path
        
        # Находим активный пункт и все его родительские элементы
        def find_active_branch(items):
            for item in items:
                if item.get_url() == current_path:
                    return [item]
                children_result = find_active_branch(item.children.all())
                if children_result:
                    return [item] + children_result
            return []
        
        # Получаем элементы до активного пункта
        active_branch = find_active_branch(menu_items)
        active_branch_ids = {item.id for item in active_branch}
        
        def render_items(items):
            html = ''
            for item in items:
                item_url = item.get_url()
                is_active = current_path == item_url
                active_class = 'active' if is_active else ''
                

                should_expand = item.id in active_branch_ids
                
                html += f'<li class="menu-item {active_class}">'
                html += f'<a href="{item_url}" class="{active_class}">{item.title}</a>'
                
                children = item.children.all()
                if children:
                    display_style = 'block' if should_expand else 'none'
                    html += f'<ul class="submenu" style="display: {display_style};">'
                    html += render_items(children)
                    html += '</ul>'
                
                html += '</li>'
            return html
        
        menu_html = f'<div class="menu_container"><p>{menu_name}</p><ul class="menu">{render_items(menu_items)}</ul></div>'
        return mark_safe(menu_html)
        
    except Exception as e:
        return mark_safe(f"<p>Ошибка загрузки меню: {str(e)}</p>")

