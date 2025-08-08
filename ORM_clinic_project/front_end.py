#DONT FORGET TO IMPORT FUNCTIONS AFTER YOU MAKE THEM
from bp_owner import view_profile, update_profile, delete_profile
from bp_auth import login, register
from bp_pets import view_pets, create_pet, update_pet, delete_pet
from models import Owners, Vets, Pets, Appointments, session
from bp_appointments import create_appointment
from bp_vets import create_vet


def welcome_menu():
    current_user = None
    while True:
        print("""
--------- Welcome to Pet Clinic --------
        1.) Login
        2.) Register
        3.) Add a vet
        4.)view vets
        
       
""")
        choice = input("select (1 or 2) or quit: ")
        if choice == '1':
            current_user = login(current_user)
            if current_user:
                return current_user

        elif choice == '2':
            current_user = register(current_user)
            if current_user:
                return current_user
        elif choice == '3':
            create_vet(current_user)
            print("")
        elif choice == '4':
            vets = session.query(Vets).all()
            if not vets:
                print("No vets available.")
            else:
                print("Available Vets:")
                for vet in vets:
                    print(f"Name: {vet.name}, Email: {vet.email}, Specialization: {vet.specialization}")    
        elif choice == 'quit':
            return
        else:
            print("Invalid response please try again.")

def owner_menu(current_user):
    while True:
        print("""
    1.) View Profile
    2.) Update Profile
    3.) Delete Profile
    4.) Back
     """)
        choice = input("choose 1-3: ")
        if choice == '1':
            view_profile(current_user)
            
        elif choice == '2':
            current_user=update_profile(current_user)
            
        elif choice == '3':
            is_deleted = 1
            delete_profile(current_user)
            if is_deleted:
                current_user = None  
                return welcome_menu()
            
        elif choice == '4':
            return 
        else:
            print("Invalid Selection.")

def pets_menu(current_user):
    while True:
        print("""
1.) View my Pets
2.) Create Pet
3.) Update Pet
4.) Delete Pet
5.) Back""")
        choice = input("choose 1-5: ")
        if choice == '1':
            view_pets(current_user)
        elif choice == '2':
            create_pet(current_user)
        elif choice == '3':
            update_pet(current_user)
        elif choice == '4':
            delete_pet(current_user)
        elif choice == '5':
            return
        else:
            print("Invalid Selection.")

def appointments_menu(current_user):
    while True:
        print("""
1.) schedule appointment
2.) view appointments
3.) reschdule appointment
4.) Complete appointment
5.) Back
""")
        choice = input("choose 1-5: ")
        if choice == '1':
            create_appointment(current_user)
        elif choice == '2':
            pets = session.query(Pets).filter_by(owner_id=current_user.id).all()
        elif choice == '3':
            appointments = session.query(Appointments).filter_by(owner_id=current_user.id).all()
        elif choice == '4':
            appointments = session.query(Appointments).filter_by(owner_id=current_user.id).all()
            pass
        elif choice =='5':
            return
        
def admin_menu(current_user):
    pass
    


def main():
    
    # current_user = welcome_menu() 
    current_user = session.get(Owners, 1)  

    #After you test you login and register functions, it might be more efficient
    #to set current_user to a user in your db so you don't have to log in everytime
    #you want to test something.
    
    if current_user:
        while True:
            print("""
        --------- Pet Clinic --------
        1.) Manage Profile
        2.) My Pets
        3.) My Appointments
        """)
            choice = input("choose 1-3: ")
            if choice == '1':
                owner_menu(current_user)
            elif choice == '2':
                pets_menu(current_user)
            elif choice == '3':
                appointments_menu(current_user)
            else:
                print("Invalid Selection.")
    
main()
    
