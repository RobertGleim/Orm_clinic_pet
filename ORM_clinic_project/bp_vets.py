from models import session, Pets, Vets, Appointments
from datetime import datetime

#Create new appointment
#display pets
#Choose the pet you wish to create an appointment for
#query them out of the db using their name
#display vets
#Choose the vet you with to create an appointment with
#Query them out of the db
#Gather the rest of the info for the appointment
#Convert the date string to python date object
#Create the Appointment() (remind you'll need the pet id and the vet id)


def create_vet  (current_user):
    print("Please fill in the following information:")
    name = input("Enter your name: ")
    email = input("Enter your email: ")
    speciaslization = input("Enter your specialization: ")
    vet_data = {
        "name": name,
        "email": email,
        "specialization": speciaslization
    }
    try:
        new_vet = Vets(**vet_data)
        session.add(new_vet)
        session.commit()
        print("Registration successful!")
        return new_vet
    except Exception as e:
        print(f"Registration failed: {e}")
        return
    
    
vet1 = Vets(name="Dr. Dizzy", specialization="Anesthesiologist", email="dylank@clinic.com")
vet2 = Vets(name="Dr. James Brown", specialization="Surgery", email="james.brown@clinic.com")
vet3 = Vets(name="Dr. Lisa Garcia", specialization="Dermatology", email="lisa.garcia@clinic.com")
vet4 = Vets(name="Dr. Emily Wilson", specialization="General", email="emily.wilson@clinic.com")

session.add_all([vet1,vet2,vet3,vet4])
session.commit()
    