from django.shortcuts import render

from rest_framework import viewsets, status
from .models import Candidate, Interview
from .serializers import CandidateSerializer, InterviewSerializer, InterviewStatusSerializer
from rest_framework import mixins, viewsets

from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status
from django.utils import timezone
from rest_framework.decorators import api_view
# Create your views here.

# class CandidateViewSet(viewsets.ModelViewSet):
#     queryset = Candidate.objects.all()
#     serializer_class = CandidateSerializer
#     http_method_names = ["get", "post"]

class CandidateViewSet(viewsets.ModelViewSet):

    queryset = Candidate.objects.all()
    serializer_class = CandidateSerializer

    def get_queryset(self):

        queryset = Candidate.objects.all()

        skill = self.request.query_params.get("skill")
        experience_gt = self.request.query_params.get("experience_gt")

        if skill:
            queryset = queryset.filter(skills__icontains=skill)

        if experience_gt:
            queryset = queryset.filter(
                experience_years__gt=experience_gt
            )

        return queryset


# class InterviewViewSet(viewsets.ModelViewSet):
#     queryset = Interview.objects.all()
#     http_method_names = ["get", "post", "patch"]

#     def get_serializer_class(self):
#         if self.action == "update_status":
#             return InterviewStatusSerializer
#         return InterviewSerializer

#     @action(detail=True, methods=["patch"], url_path="status")
#     def update_status(self, request, pk=None):
#         interview = self.get_object()

#         serializer = self.get_serializer(
#             interview,
#             data=request.data,
#             partial=True
#         )

#         serializer.is_valid(raise_exception=True)
#         serializer.save()

#         return Response(serializer.data, status=status.HTTP_200_OK)

from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status

from .models import Interview
from .serializers import InterviewSerializer, InterviewStatusSerializer


class InterviewViewSet(viewsets.ModelViewSet):

    queryset = Interview.objects.all()
    serializer_class = InterviewSerializer

    def get_queryset(self):

        queryset = Interview.objects.all()

        interview_status = self.request.query_params.get("status")

        if interview_status:
            queryset = queryset.filter(status=interview_status)

        return queryset

    @action(detail=True, methods=["patch"], url_path="status")
    def update_status(self, request, pk=None):

        interview = self.get_object()

        serializer = InterviewStatusSerializer(
            interview,
            data=request.data,
            partial=True
        )

        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(serializer.data)

"Dashboard API"
@api_view(["GET"])
def dashboard(request):
    data = {
        "total_candidates": Candidate.objects.count(),
        "total_interviews": Interview.objects.count(),
        "completed_interviews": Interview.objects.filter(
            status=Interview.Status.COMPLETED
        ).count(),
        "cancelled_interviews": Interview.objects.filter(
            status=Interview.Status.CANCELLED
        ).count(),
        "upcoming_interviews": Interview.objects.filter(
            status=Interview.Status.SCHEDULED,
            start_time__gt=timezone.now()
        ).count(),
    }

    return Response(data)