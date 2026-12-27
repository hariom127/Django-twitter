from django.shortcuts import redirect, render, get_object_or_404
from .models import Tweet
from .forms import TweetForm, UserRegistrationForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required


# Sample content for the home page sidebar.
# TODO: replace with database queries once these models exist.
SAMPLE_TRENDS = [
    {'category': 'Technology', 'name': '#Django', 'count': '12.4K'},
    {'category': 'Programming', 'name': 'Python', 'count': '48.1K'},
    {'category': 'Design', 'name': '#TailwindCSS', 'count': '8,210'},
    {'category': 'Sports', 'name': 'Cricket', 'count': '96.7K'},
]

SAMPLE_SUGGESTIONS = [
    {'name': 'Nina Rossi', 'username': 'ninarossi', 'color': 'bg-fuchsia-600'},
    {'name': 'Omar Khan', 'username': 'omarkhan', 'color': 'bg-teal-600'},
    {'name': 'Leo Martin', 'username': 'leomartin', 'color': 'bg-orange-600'},
]


@login_required
def create_tweet(request):
    if request.method == 'POST':
        form = TweetForm(request.POST, request.FILES)
        if form.is_valid():
            tweet = form.save(commit=False) # commit=False to avoid saving to the database yet
            tweet.user = request.user
            tweet.save()
            return redirect('home')
    else:
        form = TweetForm()
    return render(request, 'tweet/create.html', {'form': form})

def home(request):
    tweets = Tweet.objects.select_related('user').order_by('-created_at')
    return render(request, 'tweet/home.html', {
        'form': TweetForm(),
        'tweets': tweets,
        'trends': SAMPLE_TRENDS,
        'suggestions': SAMPLE_SUGGESTIONS,
    })

@login_required
def edit_tweet(request, tweet_id):
    tweet = get_object_or_404(Tweet, id=tweet_id, user=request.user)
    if request.method == 'POST':
        form = TweetForm(request.POST, request.FILES, instance=tweet)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = TweetForm(instance=tweet)
    return render(request, 'tweet/create.html', {'form': form, 'tweet': tweet})

def register(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password1'])  # Hash the password
            user.save()
            login(request, user)  # Log the user in after registration
            return redirect('home')  # Redirect to home page after successful registration
    else:
        form = UserRegistrationForm()
    return render(request, 'registration/register.html', {'form': form})