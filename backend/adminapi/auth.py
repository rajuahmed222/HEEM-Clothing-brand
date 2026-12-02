"""Sign-in for the HEEM admin screens. Separate from the customer login: only staff accounts can use it,
and a customer account gets exactly the same "incorrect" answer as a wrong password, so the page never
reveals which emails belong to staff."""
from django.contrib.auth import get_user_model
from django.db.models import Q
from rest_framework.authtoken.models import Token
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.throttling import ScopedRateThrottle
from rest_framework.views import APIView

from accounts.serializers import UserSerializer

User = get_user_model()
WRONG = {'detail': 'Incorrect email or password.'}


class AdminLoginView(APIView):
    permission_classes = [AllowAny]
    authentication_classes = []
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = 'auth'  # same limit as customer sign-in (10 a minute)

    def post(self, request):
        ident = str(request.data.get('email') or '').strip()
        password = str(request.data.get('password') or '')
        user = None
        if ident and password:
            # the email, or the Django username (older staff accounts such as "rajuahmed" have a different username)
            cand = User.objects.filter(Q(email__iexact=ident) | Q(username__iexact=ident), is_staff=True, is_active=True).first()
            if cand and cand.check_password(password):
                user = cand
        if not user:
            return Response(WRONG, status=400)
        token, _ = Token.objects.get_or_create(user=user)
        return Response({'token': token.key, 'user': UserSerializer(user, context={'request': request}).data})