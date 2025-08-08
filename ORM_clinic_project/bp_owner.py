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
    owner = session.query(Owners).filter_by(id=current_user.id).first()
    if owner:
        print(f"Name: {owner.name}")
        print(f"Email: {owner.email}")
        print(f"Phone: {owner.phone}")
        print(f"password: {owner.password}")
        print(f"Pets: {[pet.name for pet in owner.pets]}")
    else:
        print("User not found.")
        
def update_profile(current_user):
    owner = session.query(Owners).filter_by(id=current_user.id).first()
    if owner:
        print("======= Current Profile: =======")
        view_profile(current_user)
        
        name = input("Enter new name (Press Enter to skip): ")
        email = input("Enter new email (Press Enter to skip): ")
        phone = input("Enter new phone (Press Enter to skip): ")
        password = input("Enter new password (Press Enter to skip): ")
        
        
        if name:
            owner.name = name
        if email:
            owner.email = email
        if phone:
            owner.phone = phone
        if password:
            owner.password = password 
         
        
        session.commit()
        print("Profile updated")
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
        
    