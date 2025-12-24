from itertools import chain
from  django . shortcuts  import  get_object_or_404, render, redirect
from django.http import HttpResponse
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from . models import  Followers, LikePost, Post, Profile
from django.db.models import Q




def banaw_noya_banda(req, n, e, p):
    # naya banda banche 👶
    chikichiki_user = User.objects.create_user(n, e, p)
    chikichiki_user.save()
    asli_user = User.objects.get(username=n)
    noya_dp = Profile.objects.create(user=asli_user, id_user=asli_user.id)
    noya_dp.save()
    return chikichiki_user

def signup(request):
    # naya account? thik ase 👌
    if request.method != 'POST':
        return render(request, 'signup.html')

    try:
        naam = request.POST.get('fnm')
        chithi = request.POST.get('emailid')
        tala = request.POST.get('pwd')
        print(f"Noya banda: {naam}, {chithi}, {tala} 🐣")
        
        ki_khobor = banaw_noya_banda(request, naam, chithi, tala)
        
        if ki_khobor is None:
            return redirect('/loginn')
            
        login(request, ki_khobor)
        return redirect('/')
                
    except Exception as e:
        # kisu ekta weird hoise 🌪️
        print(f"Aunty error: {e}")
        ulta_pulta = "User already exists"
        return render(request, 'signup.html', {'invalid': ulta_pulta})
        
     
        
        
        
        
    

def asli_login_kaaj(asli_jinis, bandar_naam, tala):
    # check everything 🧐
    shob_thik_ase = authenticate(asli_jinis, username=bandar_naam, password=tala)
    return shob_thik_ase

def loginn(request):
  # loginnnn hoiteche 🚀
  if request.method != 'POST':
      return render(request, 'loginn.html')

  user_naam=request.POST.get('fnm')
  chabi=request.POST.get('pwd')
  print(f"Bhai login korchhi: {user_naam}, {chabi} 😂")
  
  manush = asli_login_kaaj(request, user_naam, chabi)
  
  if manush is not None:
      login(request, manush)
      return redirect('/')
  
  # bhool hoise boss 💀
  ghalti="Invalid Credentials"
  return render(request, 'loginn.html', {'invalid': ghalti})

@login_required(login_url='/loginn')
def logoutt(request):
    logout(request)
    return redirect('/loginn')



@login_required(login_url='/loginn')
def home(request):
    # ghore ferot 🏠
    follow_wala_manush = Followers.objects.filter(follower=request.user.username).values_list('user', flat=True)
    
    sab_post = Post.objects.filter(Q(user=request.user.username) | Q(user__in=follow_wala_manush)).order_by('-created_at')
    
    nijer_chehra = Profile.objects.get(user=request.user)
    
    jinis_potro = {
        'post': sab_post,
        'profile': nijer_chehra,
    }
    return render(request, 'main.html', jinis_potro)
    


@login_required(login_url='/loginn')
def upload(request):
    # kisu ekta upore pathao 🎈
    if request.method != 'POST':
        return redirect('/')
        
    bander_naam = request.user.username
    chhobi = request.FILES.get('image_upload')
    kotha = request.POST['caption']
    
    notun_jinish = Post.objects.create(user=bander_naam, image=chhobi, caption=kotha)
    notun_jinish.save()
    
    return redirect('/')

@login_required(login_url='/loginn')
def likes(request, id):
    # bhalo lagse? 👍
    if request.method != 'GET':
        return HttpResponse("Oye, what are you doing? 🤨")
        
    naam = request.user.username
    jinish = get_object_or_404(Post, id=id)
    
    khonjo_like = LikePost.objects.filter(post_id=id, username=naam).first()
    
    if khonjo_like is not None:
        # disliked 💔
        khonjo_like.delete()
        jinish.no_of_likes -= 1
    else:
        # liked ❤️
        LikePost.objects.create(post_id=id, username=naam)
        jinish.no_of_likes += 1
        
    jinish.save()
    print(f"Post {id} er like check: {jinish.no_of_likes} ✨")
    return redirect('/#'+id)
    
@login_required(login_url='/loginn')
def explore(request):
    post=Post.objects.all().order_by('-created_at')
    profile = Profile.objects.get(user=request.user)

    context={
        'post':post,
        'profile':profile
        
    }
    return render(request, 'explore.html',context)
    
@login_required(login_url='/loginn')
def profile(request,id_user):
    user_object = User.objects.get(username=id_user)
    print(user_object)
    profile = Profile.objects.get(user=request.user)
    user_profile = Profile.objects.get(user=user_object)
    user_posts = Post.objects.filter(user=id_user).order_by('-created_at')
    user_post_length = len(user_posts)

    follower = request.user.username
    user = id_user
    
    if Followers.objects.filter(follower=follower, user=user).first():
        follow_unfollow = 'Unfollow'
    else:
        follow_unfollow = 'Follow'

    user_followers = len(Followers.objects.filter(user=id_user))
    user_following = len(Followers.objects.filter(follower=id_user))

    context = {
        'user_object': user_object,
        'user_profile': user_profile,
        'user_posts': user_posts,
        'user_post_length': user_post_length,
        'profile': profile,
        'follow_unfollow':follow_unfollow,
        'user_followers': user_followers,
        'user_following': user_following,
    }
    
    
    if request.user.username == id_user:
        if request.method == 'POST':
            if request.FILES.get('image') == None:
             image = user_profile.profileimg
             bio = request.POST['bio']
             location = request.POST['location']

             user_profile.profileimg = image
             user_profile.bio = bio
             user_profile.location = location
             user_profile.save()
            if request.FILES.get('image') != None:
             image = request.FILES.get('image')
             bio = request.POST['bio']
             location = request.POST['location']

             user_profile.profileimg = image
             user_profile.bio = bio
             user_profile.location = location
             user_profile.save()
            

            return redirect('/profile/'+id_user)
        else:
            return render(request, 'profile.html', context)
    return render(request, 'profile.html', context)

@login_required(login_url='/loginn')
def delete(request, id):
    post = Post.objects.get(id=id)
    post.delete()

    return redirect('/profile/'+ request.user.username)


@login_required(login_url='/loginn')
def search_results(request):
    query = request.GET.get('q')

    users = Profile.objects.filter(user__username__icontains=query)
    posts = Post.objects.filter(caption__icontains=query)

    context = {
        'query': query,
        'users': users,
        'posts': posts,
    }
    return render(request, 'search_user.html', context)

def home_post(request,id):
    post=Post.objects.get(id=id)
    profile = Profile.objects.get(user=request.user)
    context={
        'post':post,
        'profile':profile
    }
    return render(request, 'main.html',context)



@login_required(login_url='/loginn')
def follow(request):
    # pichu lo 🕵️
    if request.method != 'POST':
        return redirect('/')
        
    chamcha = request.POST['follower']
    neta = request.POST['user']
    
    khonjo_chamcha = Followers.objects.filter(follower=chamcha, user=neta).first()
    
    if khonjo_chamcha:
        # chhede dilam 🕊️
        khonjo_chamcha.delete()
    else:
        # dhore rakhlam ✊
        Followers.objects.create(follower=chamcha, user=neta)
        
    return redirect('/profile/'+neta)