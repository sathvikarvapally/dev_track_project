from django.shortcuts import render

# Create your views here.
import json

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt



from .models import Reporter, Issue, CriticalIssue, LowPriorityIssue


@csrf_exempt

def reporters_view(request):

    if request.method == 'GET':

        with open('reporters.json', 'r') as file:
            reporters = json.load(file)

        reporter_id = request.GET.get('id')

        if reporter_id:
            for reporter in reporters:
                if reporter['id'] == int(reporter_id):
                    return JsonResponse(reporter, status=200)

            return JsonResponse(
                {'error': 'Reporter not found'},
                status=404
            )

        return JsonResponse(
            reporters,
            safe=False,
            status=200
        )

    elif request.method == 'POST':

        data = json.loads(request.body)

        reporter = Reporter(
            id=data['id'],
            name=data['name'],
            email=data['email'],
            team=data['team']
        )

        try:
            reporter.validate()

        except ValueError as error:
            return JsonResponse(
                {'error': str(error)},
                status=400
            )

        with open('reporters.json', 'r') as file:
            reporters = json.load(file)

        reporters.append(
            reporter.to_dict()
        )

        with open('reporters.json', 'w') as file:
            json.dump(
                reporters,
                file,
                indent=4
            )

        return JsonResponse(
            reporter.to_dict(),
            status=201
        )

    return JsonResponse(
        {'error': 'Method not allowed'},
        status=405
    )


@csrf_exempt
def issues_view(request):

    if request.method == 'GET':

        with open('issues.json', 'r') as file:
            issues = json.load(file)

        issue_id = request.GET.get('id')
        status_param = request.GET.get('status')

        if issue_id:
            for issue in issues:
                if issue['id'] == int(issue_id):
                    return JsonResponse(issue, status=200)

            return JsonResponse(
                {'error': 'Issue not found'},
                status=404
            )

        if status_param:
            filtered_issues = [
                issue
                for issue in issues
                if issue['status'] == status_param
            ]

            return JsonResponse(
                filtered_issues,
                safe=False,
                status=200
            )

        return JsonResponse(
            issues,
            safe=False,
            status=200
        )

    elif request.method == 'POST':

        data = json.loads(request.body)

        if data['priority'] == 'critical':
            issue = CriticalIssue(
                id=data['id'],
                title=data['title'],
                description=data['description'],
                status=data['status'],
                priority=data['priority'],
                reporter_id=data['reporter_id']
            )

        elif data['priority'] == 'low':
            issue = LowPriorityIssue(
                id=data['id'],
                title=data['title'],
                description=data['description'],
                status=data['status'],
                priority=data['priority'],
                reporter_id=data['reporter_id']
            )

        else:
            issue = Issue(
                id=data['id'],
                title=data['title'],
                description=data['description'],
                status=data['status'],
                priority=data['priority'],
                reporter_id=data['reporter_id']
            )

        try:
            issue.validate()

        except ValueError as error:
            return JsonResponse(
                {'error': str(error)},
                status=400
            )

        with open('issues.json', 'r') as file:
            issues = json.load(file)

        issue_data = issue.to_dict()

        issues.append(issue_data)

        with open('issues.json', 'w') as file:
            json.dump(
                issues,
                file,
                indent=4
            )

        response_data = issue.to_dict()
        response_data['message'] = issue.describe()

        return JsonResponse(
            response_data,
            status=201
        )

    return JsonResponse(
        {'error': 'Method not allowed'},
        status=405
    )