from django.shortcuts import render

# Sample content for the home page design.
# TODO: replace with database queries once the models exist.
SAMPLE_TWEETS = [
    {'name': 'Asha Verma', 'username': 'asha_codes', 'time': '2m', 'color': 'bg-violet-500',
     'text': 'Just deployed my first Django app! 🚀\nThe admin panel still feels like magic.',
     'replies': 12, 'retweets': 34, 'likes': 210},
    {'name': 'Dev Patel', 'username': 'devpatel', 'time': '18m', 'color': 'bg-emerald-600',
     'text': 'Hot take: writing the README first makes the code better.',
     'replies': 45, 'retweets': 88, 'likes': 640},
    {'name': 'Maya Lin', 'username': 'mayalin', 'time': '1h', 'color': 'bg-rose-500',
     'text': 'Morning run, strong coffee, zero meetings. Today is going to be a good one ☕',
     'replies': 7, 'retweets': 5, 'likes': 132},
    {'name': 'Python Tips', 'username': 'python_tips', 'time': '3h', 'color': 'bg-amber-600',
     'text': 'Use enumerate() instead of range(len(items)).\n\nfor i, item in enumerate(items, start=1):\n    print(i, item)',
     'replies': 19, 'retweets': 156, 'likes': 983},
    {'name': 'Sam Carter', 'username': 'samcarter', 'time': '5h', 'color': 'bg-sky-600',
     'text': 'Tailwind clicked for me once I stopped fighting it and just started building.',
     'replies': 23, 'retweets': 41, 'likes': 377},
]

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


def index(request):
    return render(request, 'tweet/home.html', {
        'tweets': SAMPLE_TWEETS,
        'trends': SAMPLE_TRENDS,
        'suggestions': SAMPLE_SUGGESTIONS,
    })
