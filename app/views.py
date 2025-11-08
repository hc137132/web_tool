from django.shortcuts import render

# Create your views here.
def web_tool(request):

    return render(request, 'web_tool.html')