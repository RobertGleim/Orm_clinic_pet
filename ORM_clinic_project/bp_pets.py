from models import Pets, session

#view pets function
#Takes in current user
#Loops over all of the current users pets (use the .pets relationship attribute to get list of pets)
#prints the pets info

#Create pets function
#gets pets info from user
#create Pets() from the info
#print new pet


#Update pets function
#display current users pets
#allow them to select a pet BY NAME
#query that pet from the database
#get updated info from the user
#set that pets info to the new info
#commit changes
#print new pet info


#Delete pets function
#display current users pets
#allow them to select a pet BY NAME
#query that pet from the database
#Ask user if they are sure they want to delete this pet
#delete pet from the session
#commit changes


def view_pets(current_user):
    print(f"---------- {current_user.name}'s Pets ----------")
    pets = session.query(Pets).filter_by(owner_id=current_user.id).all()
    if pets:
        for pet in pets:
            print(f"""
    Pet Name: {pet.name}
    Species: {pet.species}
    Breed: {pet.breed}
    Age: {pet.age}
    """)
    else:
        print("No pets found for this owner.")
        
        
def create_pet(current_user):
    name = input("Enter pet's Name: ")
    species = input("Enter pet's Species: ")
    breed = input("Enter pet's Breed: ")
    age = input("Enter pet's Age: ")
    owner_id = current_user.id
    
    new_pet = Pets(name=name, species=species, age=age, breed=breed, owner_id=current_user.id)
    session.add(new_pet)
    session.commit()
    
    print(f"""--- New pet added for  {current_user.name} ---
    Name: {new_pet.name}
    Species: {new_pet.species} 
    Breed: {new_pet.breed} 
    Age: {new_pet.age}
    """)
    
def update_pet(current_user):
    view_pets(current_user)
    pet_name = input("Enter the name of the pet you want to update: (please type the name exactly as it appears) ")
    
    pet = session.query(Pets).filter_by(name=pet_name, owner_id=current_user.id).first()
    if pet:
        print(f"""------Current info ------
    Name: {pet.name} 
    Species: {pet.species} 
    Breed: {pet.breed} 
    Age: {pet.age}
    """)
        
        name = input("Enter new name (Press Enter to skip): ")
        species = input("Enter new type (Press Enter to skip): ")
        breed = input("Enter new breed (Press Enter to skip): ")
        age = input("Enter new age (Press Enter to skip): ")
        
        if name:
            pet.name = name
        if species:
            pet.species = species
        if breed:
            pet.breed = breed
        if age:
            pet.age = age
            
        session.commit()
        print(f"""Pet updated: 
    Name: {pet.name} 
    Species: {pet.species} 
    Breed: {pet.breed} 
    Age: {pet.age}
    """)
    else:
        print("Pet not found.")
        
def delete_pet(current_user):
    view_pets(current_user)
    pet_name = input("Enter the name of the pet you want to delete: ")
    
    pet = session.query(Pets).filter_by(name=pet_name, owner_id=current_user.id).first()
    if pet:
        choice = input(f"Are you sure you want to delete {pet.name}? (yes/no): ")
        if choice.lower() == 'yes':
            session.delete(pet)
            session.commit()
            print(f"Pet {pet.name} has been removed from your profile.")
        else:
            print("Deletion cancelled.")
    else:
        print("Pet not found.")
