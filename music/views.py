from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.models import User, auth
from django.contrib.auth.decorators import login_required


# =========================
# DEMO IMAGE URLs (PUBLIC)
# =========================
ARTIST_IMAGES = [
    "https://picsum.photos/200?1",
    "https://picsum.photos/200?2",
    "https://picsum.photos/200?3",
    "https://picsum.photos/200?4",
    "https://picsum.photos/200?5",
]

TRACK_IMAGES = [
    "https://picsum.photos/300?11",
    "https://picsum.photos/300?12",
    "https://picsum.photos/300?13",
    "https://picsum.photos/300?14",
    "https://picsum.photos/300?15",
    "https://picsum.photos/300?16",
]

HEADER_IMAGE = "https://picsum.photos/1200/400"


# =========================
# DEMO DATA FUNCTIONS
# =========================

def top_artists():
    names = ["Taylor Swift", "Drake", "The Weeknd", "Ariana Grande", "Ed Sheeran"]
    artists = []

    for i, name in enumerate(names):
        artists.append((name, ARTIST_IMAGES[i], str(i + 1)))

    return artists


def top_tracks():
    names = [
        ("Blinding Lights", "The Weeknd"),
        ("Shape of You", "Ed Sheeran"),
        ("Anti-Hero", "Taylor Swift"),
        ("God’s Plan", "Drake"),
        ("Save Your Tears", "The Weeknd"),
        ("7 Rings", "Ariana Grande"),
    ]

    tracks = []

    for i, (name, artist) in enumerate(names):
        tracks.append({
            "id": str(100 + i),
            "name": name,
            "artist": artist,
            "cover_url": TRACK_IMAGES[i],
        })

    return tracks * 3   # 18 tracks total


def get_audio_etails(query):
    return [
        "https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3",
        "3:45"
    ]


# =========================
# VIEWS
# =========================

@login_required(login_url='login')
def index(request):
    tracks = top_tracks()

    context = {
        "artists_info": top_artists(),
        "first_six_tracks": tracks[:6],
        "second_six_tracks": tracks[6:12],
        "third_six_tracks": tracks[12:18],
    }
    return render(request, "index.html", context)


def music(request, pk):
    audio_url, duration_text = get_audio_etails("demo")

    context = {
        "track_name": "Blinding Lights",
        "artist_name": "The Weeknd",
        "audio_url": audio_url,
        "duration_text": duration_text,
        "track_image": TRACK_IMAGES[0],
    }
    return render(request, "music.html", context)


def search(request):
    demo_tracks = top_tracks()[:6]

    context = {
        "search_results_count": len(demo_tracks),
        "track_list": [
            {
                "track_name": t["name"],
                "artist_name": t["artist"],
                "duration": "3:45",
                "trackid": t["id"],
                "track_image": t["cover_url"],
            }
            for t in demo_tracks
        ],
    }
    return render(request, "search.html", context)


def profile(request, pk):
    artist_data = {
        "name": "The Weeknd",
        "monthlyListeners": "105,000,000",
        "headerUrl": HEADER_IMAGE,
        "topTracks": [
            {
                "id": "101",
                "name": "Blinding Lights",
                "durationText": "3:45",
                "playCount": "2.5B",
                "track_image": TRACK_IMAGES[0],
            },
            {
                "id": "105",
                "name": "Save Your Tears",
                "durationText": "3:35",
                "playCount": "1.8B",
                "track_image": TRACK_IMAGES[1],
            },
        ],
    }
    return render(request, "profile.html", artist_data)


# =========================
# AUTH
# =========================

def login(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]

        user = auth.authenticate(username=username, password=password)

        if user:
            auth.login(request, user)
            return redirect("/")
        else:
            messages.info(request, "Invalid credentials")
            return redirect("login")

    return render(request, "login.html")


def signup(request):
    if request.method == "POST":
        email = request.POST["email"]
        username = request.POST["username"]
        password = request.POST["password"]
        password2 = request.POST["password2"]

        if password != password2:
            messages.info(request, "Passwords do not match")
            return redirect("signup")

        if User.objects.filter(username=username).exists():
            messages.info(request, "Username already taken")
            return redirect("signup")

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )
        user.save()

        auth.login(request, user)
        return redirect("/")

    return render(request, "signup.html")


@login_required(login_url="login")
def logout(request):
    auth.logout(request)
    return redirect("login")
