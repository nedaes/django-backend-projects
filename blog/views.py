from rest_framework import permissions
from rest_framework.generics import ListCreateAPIView, RetrieveDestroyAPIView

from .models import Post
from .permissions import IsAuthorOrAdminOrReadonly
from .serializers import PostSerializer


class PostListCreate(ListCreateAPIView):
    queryset = Post.objects.select_related("author").order_by("-created_at", "-pk")
    serializer_class = PostSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)


post_list_create = PostListCreate.as_view()


class PostRetrieveDestroy(RetrieveDestroyAPIView):
    queryset = Post.objects.select_related("author").order_by("-created_at", "-pk")
    serializer_class = PostSerializer
    permission_classes = (permissions.IsAuthenticated, IsAuthorOrAdminOrReadonly)


post_detail_delete = PostRetrieveDestroy.as_view()
