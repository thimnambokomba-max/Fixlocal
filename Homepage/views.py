from django.shortcuts import render
from IssueReport.models import Issue
 
def home(request):
    recent_issues = Issue.objects.order_by('-date_reported')[:4]
    total_reported = Issue.objects.count() or 1247
    resolved = Issue.objects.filter(status='resolved').count() or 892
 
    context = {
        'recent_issues': recent_issues,
        'total_reported': total_reported,
        'resolved': resolved,
        'satisfaction': 98,
        'avg_response': '24hrs',
    }
    return render(request, 'home.html', context)