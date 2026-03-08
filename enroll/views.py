from encodings import CodecRegistryError
from multiprocessing import context
from urllib import request
from django.http import  JsonResponse
from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib import messages
from .forms import CompanyForm,postForm
from enroll.models import newuser , Contact, Hospital,Bookambulance,Hospitaldetails,Area,Ambulance
# from .forms import Companyreg
# import swal from sweetalert
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404


from django.contrib.auth import authenticate

# Create your views here.


def navbar(request):
    return render(request, 'base.html')

def amol(request):

    return render(request, 'home.html')
def about(request):
    return render(request, 'about.html')
def help(request):
    return render(request, 'help.html')
def contact(request):
    return render(request, 'contact.html')

def user_login(request):
  
        if request.method== 'POST':
            try:
                Userdetailes=newuser.objects.get(Username=request.POST['Username'], pass1=request.POST['pass1'])
                print("Username=",Userdetailes)
                request.session['Username']=Userdetailes.Username
                messages.success(request,"successfully login")
                return redirect('user_home')
            except newuser.DoesNotExist as e:   
                messages.error(request,"Username/ Password Invalied...!")
        return render(request, 'user_login.html')
   

def user_registration(request):
    if request.method == 'POST':
        Username=request.POST['Username']
        fname=request.POST['fname']
        lname=request.POST['lname']
        email=request.POST['email']
        pass1=request.POST['pass1']
        pass2=request.POST['pass2']

        if pass1 !=pass2:
            messages.error(request,"password do not match")
            return redirect('user_registration')
        newuser(Username=Username, fname=fname, lname=lname, email=email, pass1=pass1, pass2=pass2).save()
        messages.success(request, 'The new user '+request.POST['Username']+ " IS saved successfully..!")
        return redirect('user_login')
    else:
        return render(request, 'user_registration.html')
    
def user_logout(request):
    # logout(request)
    messages.success(request,"successfully logout..!")
    return redirect('amol')

# user changepassword

def user_changepassword(request):
    return render(request, 'user_changepassword.html')

def user_home(request):
    return render(request, 'user_home.html')

def user_contact(request):
    if request.method=='POST':
        name=request.POST['name']
        email=request.POST['email']
        phone=request.POST['phone']
        desc=request.POST['desc']
        contacts= Contact(name=name,email=email,phone=phone,desc=desc)
        contacts.save()    
        return redirect('user_contact')
    else:
        return render(request, 'user_contact.html')

def user_searchambulance(request):
    return render (request, 'user_searchambulance.html')

def search(request):
    query=request.GET['query']
    form=Hospitaldetails.objects.filter(haddress__icontains=query)
    return render (request, 'search.html',{'forms':form})

def map(request):
    # form=Bookambulance.objects.all()
    form = Bookambulance.objects.latest('id')

    return render(request,'map.html',{'form':form})


def ambulance(request):
    form = Ambulance.objects.all()
    return render(request,'ambulance.html',{'forms':form})


def ambulance_update(request, id):
    # if request.user.is_authenticated:
        if request.method =='POST':
            pi=Ambulance.objects.get(pk=id)
            fm = postForm(request.POST,instance=pi)
            if fm.is_valid():
                fm.save()
                return redirect('ambulance')  
        else:
            pi=Ambulance.objects.get(pk=id)
            fm = postForm(instance=pi)
        return render(request,'ambulance_update.html', {'form':fm })
        
        # return redirect('hospital')

    



def user_bookambulance(request,id):
  
    if request.method =='POST':
        pi=Hospitaldetails.objects.get(pk=id)
        fm = CompanyForm(request.POST,instance=pi)
        print(request)
        if fm.is_valid():
            fname=request.POST['fname']
            lname=request.POST['lname']
            hname=request.POST['hname']
            address=request.POST['address']
            uphone=request.POST['uphone']
            
            age=request.POST['age']
            gender=request.POST['gender']
            fm=Bookambulance(fname=fname, lname=lname,hname=hname, address=address, uphone=uphone,age=age,gender=gender)
            fm.save()
            return redirect("map") 
    else:
        pi=Hospitaldetails.objects.get(pk=id)
        fm = CompanyForm(instance=pi)
        
    return render(request,'user_bookambulance.html', {'form':fm })
   

# def user_bookambulance(request):
#     if request.method == 'POST':
#         fname=request.POST['fname']
#         lname=request.POST['lname']
       
#         address=request.POST['address']
#         uphone=request.POST['uphone']
#         tambulance=request.POST['tambulance']
#         age=request.POST['age']
#         gender=request.POST['gender']
#         Bookambulance(fname=fname, lname=lname, address=address, uphone=uphone, tambulance=tambulance,age=age,gender=gender).save()
#         # messages.success(request, 'The new user '+request.POST['Username']+ " IS saved successfully..!")
#         return redirect('map')
#     else:
#         return render(request, 'user_bookambulance.html')






    
def admin_registration(request):
    if request.method == 'POST':
        Username=request.POST['Username']
        fname=request.POST['fname']
        lname=request.POST['lname']
        email=request.POST['email']
        pass1=request.POST['pass1']
        pass2=request.POST['pass2']
        if pass1 !=pass2:
            messages.error(request,"password do not match")
            return redirect('user_registration')
        newuser(Username=Username, fname=fname, lname=lname, email=email, pass1=pass1, pass2=pass2).save()
        messages.success(request, 'The new user '+request.POST['Username']+ " IS saved successfully..!")
        return redirect('admin_login')
    else:
        return render(request, 'admin_registration.html')


def admin_login(request):
    if request.method== 'POST':
        try:
            Userdetailes=newuser.objects.get(Username=request.POST['Username'], pass1=request.POST['pass1'])
            print("Username=",Userdetailes)
            request.session['Username']=Userdetailes.Username
            messages.success(request,"successfully login")
            return redirect('admin_home')
        except newuser.DoesNotExist as e:   
            messages.error(request,"Username/ Password Invalied...!")
    return render(request, 'admin_login.html')

def admin_home(request):
    return render(request, 'admin_home.html')

def admin_contact(request):
    form=Contact.objects.all()
    return render(request, 'admin_contact.html', {'forms':form})



def admin_logout(request):
    messages.success(request,"successfully logout..!")
    return redirect('amol')

def view_user(request):
    form=newuser.objects.all()
    return render(request,'view_user.html' , {'forms':form})

def hospital_ambulance(request):
    if request.method=='POST':
        hname=request.POST['hname']
        address=request.POST['address']
        area=request.POST['area']
        ambno=request.POST['ambno']
        dname=request.POST['dname']
        phone=request.POST['phone']
        hospital= Hospital(hname=hname,address=address,ambno=ambno,dname= dname, phone=phone,area=area)
        hospital.save()    
        return redirect('hospital_ambulance')
    else:
        return render(request, 'hospital_ambulance.html')

def views_booking_detailes(request):
    # user = request.user
    form = Bookambulance.objects.all()
    return render (request, 'views_booking_detailes.html', {'forms': form})

def ambulance_type(request):
    return render(request, 'ambulance_type.html')


def admin_about(request):
    return render(request, 'admin_about.html')



def hospital(request):
    
    return render(request, 'hospital.html')


def hospital_login (request):
    if request.method== 'POST':
            try:
                Userdetailes=Hospitaldetails.objects.get(hemail=request.POST['hemail'], pass1=request.POST['pass1'])
                print("hemail=",Userdetailes)
                request.session['hemail']=Userdetailes.hemail
                messages.success(request,"successfully login")
                return redirect('hospital')
            except Hospitaldetails.DoesNotExist as e:   
                messages.error(request,"Email/ Password Invalied...!")
    return render(request, 'hospital_login.html')

def hospital_registration (request):
    if request.method == 'POST':
        hname=request.POST['hname']
        htype=request.POST['htype']
        haddress=request.POST['haddress']
        hcontact=request.POST['hcontact']
        hemail=request.POST['hemail']
        ambno=request.POST['ambno']
        dname=request.POST['dname']
        dphone=request.POST['dphone']
        pass1=request.POST['pass1']
        pass2=request.POST['pass2']     
        Hospitaldetails(hname=hname,htype=htype,haddress=haddress,hcontact=hcontact, hemail=hemail,ambno=ambno,dname=dname,dphone=dphone, pass1=pass1, pass2=pass2).save()
        messages.success(request, 'The new user '+request.POST['hemail']+ " IS saved successfully..!")
        return redirect('hospital_login')
    else:
        return render(request, 'hospital_registration.html')


def hospital_logout(request):
    messages.success(request,"successfully logout..!")
    return redirect('amol')


# Shortest path dijkstra algo 
import heapq

def dijkstra(graph, start, end):
    distances = {node: float('inf') for node in graph}
    distances[start] = 0
    pq = [(0, start)]
    path = {}

    while pq:
        (curr_dist, curr_node) = heapq.heappop(pq)

        if curr_node == end:
            shortest_path = []
            while curr_node != start:
                shortest_path.append(curr_node)
                curr_node = path[curr_node]
            shortest_path.append(start)
            shortest_path.reverse()
            return shortest_path

        if curr_dist > distances[curr_node]:
            continue

        for neighbor, dist in graph[curr_node].items():
            distance = curr_dist + dist
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(pq, (distance, neighbor))
                path[neighbor] = curr_node

    return None
# @login_required(login_url='hospital_login')








def check_patient(request):
    return render(request,'check_patient.html')





def index(request):
    return render (request,'index.html')    




from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
from django.db import IntegrityError
from django.contrib.auth import login, logout, authenticate
from django.utils import timezone
from django.contrib.auth.decorators import login_required
# from .forms import ReportForm
from .models import Report
from enroll.models import newuser,reportd
from django.contrib import messages
import pdfkit
from datetime import date
from xhtml2pdf import pisa
from io import BytesIO
from django.http import HttpResponse
from django.template.loader import get_template
from django.views import View
from xhtml2pdf import pisa



# Create your views here.
personal_details = []
symptoms = []
final_output = []

def home(request):
    drop_down = ["itching", "skin_rash" ,"nodal_skin_eruptions" ,"continuous_sneezing" ,
                 "shivering" ,"chills" ,"joint_pain" ,"stomach_pain" ,"acidity" ,
                 "ulcers_on_tongue" ,"muscle_wasting" ,"vomiting" ,"burning_micturition",
                 "spotting_ urination", "fatigue" ,"weight_gain", "anxiety",
                 "cold_hands_and_feets", "mood_swings", "weight_loss", "restlessness",
                 "lethargy", "patches_in_throat", "irregular_sugar_level",
                 "cough", "high_fever", "sunken_eyes", "breathlessness", "sweating",
                 "dehydration", "indigestion", "headache", "yellowish_skin", "dark_urine",
                 "nausea", "loss_of_appetite", "pain_behind_the_eyes", "back_pain",
                 "constipation", "abdominal_pain", "diarrhoea", "mild_fever", "yellow_urine",
                 "yellowing_of_eyes", "acute_liver_failure", "swelling_of_stomach",
                 "swelled_lymph_nodes", "malaise", "blurred_and_distorted_vision", "phlegm",
                 "throat_irritation", "redness_of_eyes", "sinus_pressure", "runny_nose",
                 "congestion", "chest_pain", "weakness_in_limbs", "fast_heart_rate",
                 "pain_during_bowel_movements", "pain_in_anal_region", "bloody_stool",
                 "irritation_in_anus", "neck_pain", "dizziness", "cramps", "bruising",
                 "obesity", "swollen_legs", "swollen_blood_vessels", "puffy_face_and_eyes",
                 "enlarged_thyroid", "brittle_nails", "swollen_extremeties", "excessive_hunger",
                 "extra_marital_contacts", "drying_and_tingling_lips", "slurred_speech",
                "knee_pain", "hip_joint_pain", "muscle_weakness", "stiff_neck",
                "swelling_joints", "movement_stiffness", "spinning_movements", "loss_of_balance",
                "unsteadiness", "weakness_of_one_body_side", "loss_of_smell",
                "bladder_discomfort", "foul_smell_of urine", "continuous_feel_of_urine",
                "passage_of_gases", "internal_itching", "toxic_look_(typhos)",
                "depression", "irritability", "muscle_pain", "altered_sensorium",
                "red_spots_over_body", "belly_pain", "abnormal_menstruation",
                "dischromic _patches", "watering_from_eyes", "increased_appetite", "polyuria",
                "family_history", "mucoid_sputum", "rusty_sputum", "lack_of_concentration",
                "visual_disturbances", "receiving_blood_transfusion",
                "receiving_unsterile_injections", "coma", "stomach_bleeding",
                "distention_of_abdomen", "history_of_alcohol_consumption", "fluid_overload",
                "blood_in_sputum", "prominent_veins_on_calf", "palpitations",
                "painful_walking", "pus_filled_pimples", "blackheads", "scurring",
                "skin_peeling", "silver_like_dusting", "small_dents_in_nails",
                "inflammatory_nails", "blister", "red_sore_around_nose", "yellow_crust_ooze"]
    return render(request, "predict/home.html", {"drop_down":drop_down})

def report(request):
    return render(request, "predict/report.html", {"details":personal_details, "symptoms":symptoms, "outputs": final_output})

def myReports(request):
    return render(request, "predict/myReports.html")




def genrate_report(request):
    form=reportd.objects.all()
    return render(request,'predict/genrate_report.html',{'forms':form})



# import pyttsx3

def prediction(request):
    import numpy as np
    import pandas as pd
    from sklearn import tree
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.naive_bayes import GaussianNB
    from sklearn.metrics import accuracy_score

    # Initialize the Text-to-Speech engine
    # engine = pyttsx3.init()

    # Training data
    path_train = "enroll/templates/predict/Testing.csv"
    data_training = pd.read_csv(path_train)
    path_test = "enroll/templates/predict/Training.csv"
    data_testing = pd.read_csv(path_test)

    x_train = data_training.values[:, 0:131]
    y_train = data_training.values[:, 131:132]

    x_test = data_testing.values[:, 0:131]
    y_test = data_testing.values[:, 131:132]

    clf3 = tree.DecisionTreeClassifier()
    clf4 = RandomForestClassifier()
    gnb = GaussianNB()

    clf3.fit(x_train, y_train)
    clf4.fit(x_train, np.ravel(y_train))
    gnb = gnb.fit(x_train, np.ravel(y_train))

    y_pred_tree = clf3.predict(x_test)
    y_pred_random = clf4.predict(x_test)
    y_pred_naive = gnb.predict(x_test)

    accuracy_score_tree = accuracy_score(y_test, y_pred_tree)
    accuracy_score_random = accuracy_score(y_test, y_pred_naive)
    accuracy_score_naive = accuracy_score(y_test, y_pred_random)

    disease = {"itching": 0, "skin_rash": 0, "nodal_skin_eruptions": 0, "continuous_sneezing": 0,
               "shivering": 0, "chills": 0, "joint_pain": 0, "stomach_pain": 0, "acidity": 0,
               "ulcers_on_tongue": 0, "muscle_wasting": 0, "vomiting": 0, "burning_micturition": 0,
               "spotting_ urination": 0, "fatigue": 0, "weight_gain": 0, "anxiety": 0,
               "cold_hands_and_feets": 0, "mood_swings": 0, "weight_loss": 0, "restlessness": 0,
               "lethargy": 0, "patches_in_throat": 0, "irregular_sugar_level": 0, "cough": 0,
               "high_fever": 0, "sunken_eyes": 0, "breathlessness": 0, "sweating": 0,
               "dehydration": 0, "indigestion": 0, "headache": 0, "yellowish_skin": 0, "dark_urine": 0,
               "nausea": 0, "loss_of_appetite": 0, "pain_behind_the_eyes": 0, "back_pain": 0,
               "constipation": 0, "abdominal_pain": 0, "diarrhoea": 0, "mild_fever": 0, "yellow_urine": 0,
               "yellowing_of_eyes": 0, "acute_liver_failure": 0,
               "swelling_of_stomach": 0, "swelled_lymph_nodes": 0, "malaise": 0,
               "blurred_and_distorted_vision": 0, "phlegm": 0, "throat_irritation": 0,
               "redness_of_eyes": 0, "sinus_pressure": 0, "runny_nose": 0, "congestion": 0, "chest_pain": 0,
               "weakness_in_limbs": 0, "fast_heart_rate": 0, "pain_during_bowel_movements": 0,
               "pain_in_anal_region": 0, "bloody_stool": 0, "irritation_in_anus": 0, "neck_pain": 0,
               "dizziness": 0, "cramps": 0, "bruising": 0, "obesity": 0, "swollen_legs": 0,
               "swollen_blood_vessels": 0, "puffy_face_and_eyes": 0, "enlarged_thyroid": 0,
               "brittle_nails": 0, "swollen_extremeties": 0, "excessive_hunger": 0,
               "extra_marital_contacts": 0, "drying_and_tingling_lips": 0, "slurred_speech": 0,
               "knee_pain": 0, "hip_joint_pain": 0, "muscle_weakness": 0, "stiff_neck": 0,
               "swelling_joints": 0, "movement_stiffness": 0, "spinning_movements": 0, "loss_of_balance": 0,
               "unsteadiness": 0, "weakness_of_one_body_side": 0, "loss_of_smell": 0,
               "bladder_discomfort": 0, "foul_smell_of urine": 0, "continuous_feel_of_urine": 0,
               "passage_of_gases": 0, "internal_itching": 0, "toxic_look_(typhos)": 0,
               "depression": 0, "irritability": 0, "muscle_pain": 0, "altered_sensorium": 0,
               "red_spots_over_body": 0, "belly_pain": 0, "abnormal_menstruation": 0,
               "dischromic _patches": 0, "watering_from_eyes": 0, "increased_appetite": 0, "polyuria": 0,
               "family_history": 0, "mucoid_sputum": 0, "rusty_sputum": 0, "lack_of_concentration": 0,
               "visual_disturbances": 0, "receiving_blood_transfusion": 0,
               "receiving_unsterile_injections": 0, "coma": 0, "stomach_bleeding": 0,
               "distention_of_abdomen": 0, "history_of_alcohol_consumption": 0, "fluid_overload": 0,
               "blood_in_sputum": 0, "prominent_veins_on_calf": 0, "palpitations": 0,
               "painful_walking": 0, "pus_filled_pimples": 0, "blackheads": 0, "scurring": 0,
               "skin_peeling": 0, "silver_like_dusting": 0, "small_dents_in_nails": 0,
               "inflammatory_nails": 0, "blister": 0, "red_sore_around_nose": 0, "yellow_crust_ooze": 0,
               }
    # print(len(disease))
    name = request.GET.get("name")
    age = request.GET.get("age")
    gender = request.GET.get("gender")
    height = request.GET.get("height")
    weight = request.GET.get("weight")

    symptom1 = request.GET.get("symptom1")
    symptom2 = request.GET.get("symptom2")
    symptom3 = request.GET.get("symptom3")
    symptom4 = request.GET.get("symptom4")
    symptom5 = request.GET.get("symptom5")

    if symptom1 in disease:
        disease[symptom1] = 1
    if symptom2 in disease:
        disease[symptom2] = 1
    if symptom3 in disease:
        disease[symptom3] = 1
    if symptom4 in disease:
        disease[symptom4] = 1
    if symptom5 in disease:
        disease[symptom5] = 1

    lis = []
    # print(lis)
    for elem in disease.values():
        lis.append(elem)

    list_symptoms = [lis]
    # print(len(list_symptoms))
    output_decision = clf3.predict(list_symptoms)
    output_random = clf4.predict(list_symptoms)
    output_navie = gnb.predict(list_symptoms)

    # consult_doctor codes----------

    #   doctor_specialization = ["Rheumatologist","Cardiologist","ENT specialist","Orthopedist","Neurologist",
    #                             "Allergist/Immunologist","Urologist","Dermatologist","Gastroenterologist"]
    predicted_disease = output_navie[0]

    Rheumatologist = ['Osteoarthristis', 'Arthritis']

    Cardiologist = ['Heart attack', 'Bronchial Asthma', 'Hypertension ']

    ENT_specialist = ['(vertigo) Paroymsal  Positional Vertigo', 'Hypothyroidism']

    Orthopedist = []

    Neurologist = ['Varicose veins', 'Paralysis (brain hemorrhage)', 'Migraine', 'Cervical spondylosis']

    Allergist_Immunologist = ['Allergy', 'Pneumonia',
                              'AIDS', 'Common Cold', 'Tuberculosis', 'Malaria', 'Dengue', 'Typhoid']

    Urologist = ['Urinary tract infection',
                 'Dimorphic hemmorhoids(piles)']

    Dermatologist = ['Acne', 'Chicken pox', 'Fungal infection', 'Psoriasis', 'Impetigo']

    Gastroenterologist = ['Peptic ulcer diseae', 'GERD', 'Chronic cholestasis', 'Drug Reaction', 'Gastroenteritis',
                          'Hepatitis E',
                          'Alcoholic hepatitis', 'Jaundice', 'hepatitis A',
                          'Hepatitis B', 'Hepatitis C', 'Hepatitis D', 'Diabetes ', 'Hypoglycemia']

    if predicted_disease in Rheumatologist:
        consultdoctor = "Rheumatologist", 

    if predicted_disease in Cardiologist:
        consultdoctor = "Cardiologist"


    elif predicted_disease in ENT_specialist:
        consultdoctor = "ENT specialist"

    elif predicted_disease in Orthopedist:
        consultdoctor = "Orthopedist"

    elif predicted_disease in Neurologist:
        consultdoctor = "Neurologist"

    elif predicted_disease in Allergist_Immunologist:
        consultdoctor = "Allergist/Immunologist"

    elif predicted_disease in Urologist:
        consultdoctor = "Urologist"

    elif predicted_disease in Dermatologist:
        consultdoctor = "Dermatologist"

    elif predicted_disease in Gastroenterologist:
        consultdoctor = "Gastroenterologist"

    else:
        consultdoctor = "other"

    personal_details.clear()
    symptoms.clear()
    final_output.clear()

    personal_details.append("Name: " + name)
    personal_details.append("Age: " + age)
    personal_details.append("Gender: " + gender)
    personal_details.append("Height: " + height)
    personal_details.append("Weight: " + weight)

    symptoms.append("Symptom1: " + symptom1)
    symptoms.append("Symptom2: " + symptom2)
    symptoms.append("Symptom3: " + symptom3)
    symptoms.append("Symptom4: " + symptom4)
    symptoms.append("Symptom5: " + symptom5)

    final_output.append("Predicted disease: " + predicted_disease)
    
    # Convert predicted disease text to speech
    # engine.say("Predicted disease: " + predicted_disease)
    # engine.runAndWait()

    final_output.append("Consult to: " + consultdoctor)
    reportd(name=name,age=age,gender=gender,height=height,weight=weight,symptom1=symptom1,symptom2=symptom2,symptom3=symptom3,predicted_disease=predicted_disease,consultdoctor=consultdoctor).save()
    return render(request, "predict/prediction.html",
                  {'decision':output_decision, 'random':output_random,
                   'navie':predicted_disease, 'acc_tree':accuracy_score_tree,
                   'acc_random':accuracy_score_random, 'acc_naive':accuracy_score_naive})



