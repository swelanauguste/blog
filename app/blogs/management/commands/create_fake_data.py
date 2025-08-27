from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from blogs.models import Post, Comment
from faker import Faker
import random

User = get_user_model()
fake = Faker()

class Command(BaseCommand):
    help = "Create fake posts and comments for testing"

    def add_arguments(self, parser):
        parser.add_argument('--posts', type=int, default=10, help='Number of fake posts')
        parser.add_argument('--comments', type=int, default=5, help='Max number of comments per post')

    def handle(self, *args, **options):
        num_posts = options['posts']
        max_comments = options['comments']

        # users = User.objects.all()
        # if not users.exists():
        #     self.stdout.write(self.style.ERROR("No users found. Create users first."))
        #     return

        for _ in range(num_posts):
            # author = random.choice(users)
            post = Post.objects.create(
                title=fake.sentence(nb_words=6),
                details=fake.paragraph(nb_sentences=5),
                # author=author,
                published=True
            )
            self.stdout.write(self.style.SUCCESS(f"Created post: {post.title}"))

            for _ in range(random.randint(0, max_comments)):
                # comment_author = random.choice(users)
                comment = Comment.objects.create(
                    post=post,
                    # author=comment_author,
                    content=fake.sentence(nb_words=12),
                    approved=True
                )
                # self.stdout.write(self.style.SUCCESS(
                #     f"  - Created comment by {comment_author.username}"
                # ))

        self.stdout.write(self.style.SUCCESS("Fake blog data created successfully!"))
