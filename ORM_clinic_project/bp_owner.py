from models import Owners, session
  



#View profile function
#displays the current users info


#Update profile function
#dsiplays current user info
#allows user to update any of the fields
#commits changes 
#shows changes and returns update current_user

#Update profile function
#Ask user to confirm they want to delete
#if so delete the current user from the session
#commits changes 
#call main() to start the program over


def view_profile(current_user):
    if current_user:
        current_user.display()
    else:
        print("User not found.")
        
def update_profile(current_user):
    current_user.display()
    if current_user:
        print("======= Current Profile: =======")
        

        name = input("Enter new name (Press Enter to skip): ")
        while True:
            email = input("Enter new email (Press Enter to skip): ")
            taken_email = session.query(Owners).filter_by(email=email).first()
            if taken_email:
                print("Email is already taken. Please try another email.")
                continue
            break

        phone = input("Enter new phone (Press Enter to skip): ")
        password = input("Enter new password (Press Enter to skip): ")
        if name:
            current_user.name = name
        if email:
            current_user.email = email
        if phone:
            current_user.phone = phone
        if password:
            current_user.password = password 
         
        
        session.commit()
        print("Profile updated")
        return current_user
    else:
        print("User not found.")
        
        
def delete_profile(current_user):
    choice = input("type yes to delete your profile ")
    if choice == 'yes': 
        session.delete(current_user)
        session.commit()
        print("Profile deleted successfully.")
        return True 
    else:
        print("Profile deletion cancelled.")
        return False
        
    