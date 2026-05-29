from django.contrib import admin

from posts.models import Comment, Follow, Group, Post

admin.site.empty_value_display = '-пусто-'


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    """Административная панель для модели Post."""

    list_display = ('pk', 'text', 'pub_date', 'author', 'group')
    search_fields = ('text',)
    list_filter = ('pub_date',)


@admin.register(Group)
class GroupAdmin(admin.ModelAdmin):
    """Административная панель для модели Group."""

    list_display = ('pk', 'title', 'slug', 'description')
    search_fields = ('title',)


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    """Административная панель для модели Comment."""

    list_display = ('pk', 'text', 'author', 'post', 'created')
    search_fields = ('text',)
    list_filter = ('created',)


@admin.register(Follow)
class FollowAdmin(admin.ModelAdmin):
    """Административная панель для модели Follow."""

    list_display = ('pk', 'user', 'following')
    search_fields = ('user__username', 'following__username')
