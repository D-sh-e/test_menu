from django.shortcuts import render

def main(request, menu_name=None, title=None):
    return render(request, 'main/main.html')
