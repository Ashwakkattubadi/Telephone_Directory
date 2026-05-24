contacts = {

    "ashwak" : (9182793180, "ashwak@gmail.com"),
    "pushu"  : (94949494, "pushu@gmail"),
    "suppu"  : (98765, "suppu@gmail"),

    }

phno = set()
for nm, (ph,em) in contacts.items():
    phno.add(ph)
    # print(ph)

def add_contact(name, num, email):
    if num in phno:
        print("NUMBER ALREADY EXISTS")
        return
  
    if name in contacts.keys():
        print("CONTACT NAME ALREADY EXISTS")
        return

    contacts.update({name:(num, email)})
    phno.add(num)
    print("ADDED CONTACT SUCESSFULLY")
          

def show_contacts():
    for nam, det in contacts.items():
        print(f"{nam} = {det}")
        # print(contacts)

def search_contact(name):
    if name in contacts.keys():
        print(f"{name} = {contacts[name]}")
    else:
        print(" CONTACT NOT FOUND")


def update_contact(name,n_phno, n_em):
    if name not in contacts.keys():
        print(" CONTACT NOT FOUND")
        return
    old_num = contacts[name][0]
    
    if old_num != n_phno and n_phno in phno:
        print("NUMBER ALREADY EXISTS")
        return  
    else:
        phno.remove(old_num)
        phno.add(n_phno)
        contacts[name]=(n_phno, n_em)
        print("UPDATED SUCESSFULLY")
       

def delete_contact(name):
     if name in contacts.keys():
          old_num = contacts[name][0]
          phno.remove(old_num)
          contacts.pop(name)
          print("CONTACT DELETED SUCESSFULLY")


def menu():
    while(True):
        print("------MAIN MENU------")
        print("1)ADD CONTACT")
        print("2)SHOW CONTACTS")
        print("3)SEARCH CONTACT")
        print("4)UPDATE CONTACT")
        print("5)DELETE CONTACT")
        print("6)EXIT")
    
    
        option = input("ENTER YOUR CHOICE :-")
    
        match (option):
            case '1': 
                print("ENTER DETAILS")
                name = input("ENTER NAME :-")
                num = int(input("ENTER NUMBER :-"))
                email = input("ENTER EMAIL :-")
                add_contact(name, num, email)
        
            case '2': 
                show_contacts()
    
            case '3': 
                print("ENTER NAME TO SEARCH")
                name = input("ENTER NAME :-")
                search_contact(name)
            case '4': 
                print("ENTER DETAILS TO UPDATE")
                name = input("ENTER NAME :-")
                num = int(input("ENTER NEW NUMBER :-"))
                email = input("ENTER NEW EMAIL :-")
                update_contact(name, num, email)
            case '5': 
                print("ENTER NAME TO DELETE")
                name = input("ENTER NAME :-")
                delete_contact(name)
            case '6':
                break
            case _:
                print("INVALID OPTION ENTERED")
    
        con = input("DO YOU WANT TO CONTINUE ? (Y/N)").lower()
        if con == 'n':
            break
  


if __name__== "__main__" :
       menu()


