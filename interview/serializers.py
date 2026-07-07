from rest_framework import serializers
from .models import Candidate
from .models import Interview


class CandidateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Candidate
        fields = "__all__"


# class InterviewSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Interview
#         fields = "__all__"

#     def validate(self, attrs):
#         if attrs["end_time"] <= attrs["start_time"]:
#             raise serializers.ValidationError(
#                 "End time must be greater than start time."
#             )
#         return attrs

from datetime import timedelta

from rest_framework import serializers

from .models import Interview


from rest_framework import serializers
from .models import Interview

class InterviewSerializer(serializers.ModelSerializer):
    candidate_name = serializers.CharField(
        source="candidate.name",
        read_only=True
    )

    class Meta:
        model = Interview
        fields = "__all__"

    def validate(self, attrs):
        start_time = attrs["start_time"]
        end_time = attrs["end_time"]
        recruiter_name = attrs["recruiter_name"]
        candidate = attrs["candidate"]

        #End time must be after start time
        if end_time <= start_time:
            raise serializers.ValidationError(
                {"end_time": "End time must be greater than start time."}
            )

        #Duration between 30 minutes and 2 hours
        duration = end_time - start_time

        if duration < timedelta(minutes=30):
            raise serializers.ValidationError(
                {"duration": "Interview must be at least 30 minutes."}
            )

        if duration > timedelta(hours=2):
            raise serializers.ValidationError(
                {"duration": "Interview cannot exceed 2 hours."}
            )

        #Recruiter cannot have overlapping interviews
        recruiter_overlap = Interview.objects.filter(
            recruiter_name=recruiter_name,
            start_time__lt=end_time,
            end_time__gt=start_time,
        )

        #Candidate cannot have overlapping interviews
        candidate_overlap = Interview.objects.filter(
            candidate=candidate,
            start_time__lt=end_time,
            end_time__gt=start_time,
        )

        #Ignore current object while updating
        if self.instance:
            recruiter_overlap = recruiter_overlap.exclude(pk=self.instance.pk)
            candidate_overlap = candidate_overlap.exclude(pk=self.instance.pk)

        if recruiter_overlap.exists():
            raise serializers.ValidationError(
                {
                    "recruiter_name":
                    "Recruiter already has an interview during this time."
                }
            )

        if candidate_overlap.exists():
            raise serializers.ValidationError(
                {
                    "candidate":
                    "Candidate already has an interview during this time."
                }
            )

        return attrs


from rest_framework import serializers
from .models import Interview


class InterviewStatusSerializer(serializers.ModelSerializer):

    class Meta:
        model = Interview
        fields = ["status"]

    def validate_status(self, value):
        interview = self.instance

        if interview.status in [
            Interview.Status.COMPLETED,
            Interview.Status.CANCELLED,
        ]:
            raise serializers.ValidationError(
                f"Cannot change status once interview is {interview.status}."
            )

        if value not in [
            Interview.Status.COMPLETED,
            Interview.Status.CANCELLED,
        ]:
            raise serializers.ValidationError(
                "Scheduled interviews can only be marked as Completed or Cancelled."
            )

        return value