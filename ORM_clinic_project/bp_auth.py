from models import Owners, session #Need the Users model to create and search for users
#need the sesssion to add users to our db
from sqlalchemy.exc import IntegrityError



#Create Login function
#get email and password from user
#check database for owner with the given email
#if you find an owner, check if the found owners password is the same as the given password
#if so return user


#Create Register function
#get all info required to create an owner from the user
#try and create an Owner from the info (will fail if email is already in user)
#if you succeed return user
#except error and print message


def login_menu():
    current_user = None  # Initialize current_user
    while True:
        print("""
              1.) Login
              2.) Register
              
""")
        choice = input("select (1 or 2) or quit: ")
        if choice == '1':
            current_user = login(current_user)
        elif choice == '2':
            current_user = register(current_user)
            pass
        elif choice == 'quit':
            return
        else:
            print("Invalid response please try again.")
            
def login(current_user):
    email = input("Enter your email: ")
    password = input("Enter your password: ")
    
    owner = session.query(Owners).filter_by(email=email).first()
    if owner and owner.password == password:
        print("Login successful!")
        return owner
    else:
        print("Invalid email or password.")
        return 
    
def register(owners_data):
    print("Please fill in the following information to register:")
    name = input("Enter your name: ")
    email = input("Enter your email: ")
    phone = input("Enter your phone number: ")
    password = input("Enter your password: ")
    owners_data = {
        "name": name,
        "email": email,
        "phone": phone,
        "password": password
    }
    try:
        new_owner = Owners(**owners_data)
        session.add(new_owner)
        session.commit()
        print("Registration successful!")
        return new_owner
    except IntegrityError:
        print("Email already exists. Please try a different email.")
        session.rollback()
        return None
    except Exception as e:
        print(f"Registration failed: {e}")
        return  
    
 