from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from django.db import transaction
from django.db.models import Q, Count
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken

from .models import KBEntry, QueryLog
from .serializers import KBEntrySerializer
from .permissions import IsAdminUser


def get_access_token(user):
    refresh = RefreshToken.for_user(user)
    return str(refresh.access_token)


class RegisterView(APIView):
    authentication_classes = []
    permission_classes = []

    def post(self, request):
        username = request.data.get("username")
        password = request.data.get("password")
        email = request.data.get("email", "")
        company_name = request.data.get("company_name")

        if User.objects.filter(username=username).exists():
            return Response({"error": "Username already exists"}, status=400)

        user = User.objects.create_user(
            username=username,
            password=password,
            email=email
        )

        company = user.company
        company.company_name = company_name
        company.save()

        return Response({
            "username": user.username,
            "company_name": company.company_name,
            "api_key": company.api_key,
            "access": get_access_token(user),
        }, status=201)


class LoginView(APIView):
    authentication_classes = []
    permission_classes = []

    def post(self, request):
        user = authenticate(
            username=request.data.get("username"),
            password=request.data.get("password")
        )

        if not user:
            return Response({"error": "Invalid username or password"}, status=401)

        company = user.company

        return Response({
            "access": get_access_token(user),
            "company_name": company.company_name,
            "api_key": company.api_key,
        })


class KBQueryView(APIView):
    def post(self, request):
        search = request.data.get("search", "").strip()

        if not search:
            return Response({"error": "Search field is required"}, status=400)

        company = request.user.company

        with transaction.atomic():
            results = KBEntry.objects.filter(
                Q(question__icontains=search) | Q(answer__icontains=search)
            )
            count = results.count()

            QueryLog.objects.create(
                company=company,
                search_term=search,
                results_count=count
            )

            serializer = KBEntrySerializer(results, many=True)

        return Response({
            "search": search,
            "count": count,
            "results": serializer.data
        })


class UsageSummaryView(APIView):
    permission_classes = [IsAdminUser]

    def get(self, request):
        total_queries = QueryLog.objects.aggregate(total=Count("id"))["total"]

        active_companies = QueryLog.objects.values("company").distinct().count()

        top_search_terms = QueryLog.objects.values("search_term").annotate(
            count=Count("id")
        ).order_by("-count")[:5]

        return Response({
            "total_queries": total_queries,
            "active_companies": active_companies,
            "top_search_terms": list(top_search_terms)
        })