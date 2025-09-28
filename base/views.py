from django.shortcuts import render , redirect
from django.http import HttpResponse
from .models import Room 
from .forms import *

rooms = [
    {'id' : 1 , 'name' : 'learn python '},
    {'id' : 2 , 'name' : 'learn python '},
    {'id' : 3 , 'name' : 'learn python '},
]

def home(request) : 
    rooms = Room.objects.all() # query rewrite up dict
    return render(request , 'base/home.html'  ,{'rooms' : rooms })

def room(request , pk) :
    context = {} 
    for room in rooms : 
        if room['id'] == int(pk) : 
            context['room'] = room

    context['room'] = Room.objects.get(id=int(pk))         
    return render(request , 'base/room.html' , context)

def createRoom(request) : 
    if request.method == 'POST' : 
        #print(request.POST)  return a dict
        form = RoomForm(request.POST)
        if form.is_valid() : 
            form.save()
            return redirect('home')
    form = RoomForm()
    context = {'form' : form}
    return render(request,'base/room_form.html' , context)

def updateRoom(request, pk) : 
    room = Room.objects.get(id = int(pk))
    form = RoomForm(instance=room)
    if request.method == 'POST' :
        form = RoomForm(request.POST,instance=room)
        if form.is_valid() : 
            form.save()
            return redirect('home')
    context = {'form' : form}
    return render(request , 'base/room_form.html' , context)

def deleteRoom(request , pk) : 
    room = Room.objects.get(id=int(pk))
    if request.method == 'POST' : 
        room.delete()
        return redirect('home')
    return render(request , 'base/delete.html' , {'obj' : room}) 