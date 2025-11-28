from django.http import HttpResponse
from django.shortcuts import render


def index(request):
    return render(request, 'index.html')




def analyze(request):

    djtext = request.POST.get('text', 'default')
    #check checkbox values
    removepunc = request.POST.get('removepunc', 'off')
    fullcaps = request.POST.get('fullcaps', 'off')
    newlineremover = request.POST.get('newlineremover', "off")
    extra_space_remover = request.POST.get('extra_space_remover', "off")


    #Check which switch is on
    if removepunc == "on":
        punctuations = '''!()-_[]{};:'"\,><./?@#$%^&*~'''
        analyzed = ""

        for char in djtext:
            if char not in punctuations:
                analyzed = analyzed + char

        params = {'purpose': 'Removed punctuations', 'analyzed_text': analyzed}
        djtext = analyzed



    if fullcaps == "on":
        analyzed = ""
        for char in djtext:
            analyzed = analyzed + char.upper()

        params = {'purpose': 'Changed to uppercase', 'analyzed_text': analyzed}
        djtext = analyzed


    if(newlineremover== "on"):
        analyzed = ""
        for char in djtext:
            if char != '\n' and char != "\r":
                analyzed = analyzed + char

        params = {'purpose': 'Lines Removed', 'analyzed_text': analyzed}
        djtext= analyzed


    if(extra_space_remover == "on"):
        analyzed = ""
        for index, char in enumerate(djtext):
            if not(djtext[index] == " " and djtext[index+1]== " "):
                analyzed = analyzed + char

        params = {'purpose': 'Extra Space Removed', 'analyzed_text': analyzed}
        djtext = analyzed


    if(removepunc != "on" and fullcaps != "on" and newlineremover != "on" and extra_space_remover != "on"):
        return HttpResponse("Error")

    return render(request, 'analyze.html', params)




def about(request):
    return render(request, 'about.html')





def contact(request):
    if request.method == "POST":
        name = request.POST.get('name', '')
        email = request.POST.get('email','')
        phone = request.POST.get('phone', '')
        desc = request.POST.get('desc', '')
        #contact = Contact(name= name, email= email, phone= phone, desc= desc)
        #contact.save()
        #thank = True
        #return render(request, 'contact.html', {'thank': thank})

    return render(request, 'Contact.html')

