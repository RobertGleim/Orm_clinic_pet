from models import Owners, Pets, Vets, Appointments, session
from datetime import datetime

#IMPORTANT when creating an appointment, it is required to convert the date string
# "YYYY-MM-DD" int a python date object

date_format = "%Y-%m-%d" #This will be used to format your date

#Syntax for date conversion

# new_date = datetime.strptime("Date String", date_format)
#example
today = datetime.strptime("2025-08-08", date_format)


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

#Reschedule appointments
#Show appointments with ids (Loop over current user pets, loop over each pets appointments e.g nested loop)
#Select an appointment by id
#ask user for new date
#convert date
#update the appointment date

#Complete appointments
#Show appointments with ids (Loop over current user pets, loop over each pets appointments e.g nested loop)
#query the appointment by id
#change appointment.status to 'complete"
#print success message


def create_appointment(current_user):
    print("---------- Create Appointment ----------")
    pets = session.query(Pets).filter_by(owner_id=current_user.id).all()
    print("Select a pet for the appointment:")
    for pets, pet in enumerate(pets, start=1):
        print(f"{pets}. {pet.name} (ID: {pet.id})")
    pet_choice = int(input("Enter the number pet id to set the appointment: ")) 
    selected_pet = pets[pet_choice]
    print(f"Selected Pet: {selected_pet.name}")
    vets = session.query(Vets).all()
    vet_choice = int(input("Enter vet id to select: ")) 
    selected_vet = vets[vet_choice]
    appt_date = input("Enter the appointment date (YYYY-MM-DD): ")
    today_date = datetime.now().strftime(date_format)
    try:
        appointment_date = datetime.strptime(appt_date, date_format)
    except ValueError:
        print("Invalid date format. Please use YYYY-MM-DD.")
        return
    
    new_appointment = Appointments(
        pet_id=selected_pet.id,
        vet_id=selected_vet.id,
        date=appointment_date,
        notes=input("Enter any notes for the appointment: "),
        status='scheduled'
    )
    
    session.add(new_appointment)
    session.commit()
    
    print(f"Appointment created successfully for {selected_pet.name} with {selected_vet.name} on {appt_date}.") 
    
    
def update_appointment(current_user):
    print("---------- Update Appointment ----------")
    appointments = session.query(Appointments).filter_by(owner_id=current_user.id).all()
    
    
    
    for i, appointment in enumerate(appointments, start=1):
        print(f"{i}. {appointment.date} with Vet ID: {appointment.vet_id} (Status: {appointment.status})")
    
    appointment_choice = int(input("Enter the number of the appointment to update: ")) - 1
    selected_appointment = appointments[appointment_choice]
    
    new_date_str = input("Enter the new appointment date (YYYY-MM-DD): ")
    try:
        new_date = datetime.strptime(new_date_str, date_format)
        selected_appointment.date = new_date
        session.commit()
        print(f"Appointment updated to {new_date_str}.")
    except ValueError:
        print("Invalid date format. Please use YYYY-MM-DD.")