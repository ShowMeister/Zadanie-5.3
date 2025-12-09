from faker import Faker

class BaseContact:
    def __init__(self, first_name, last_name, phone, email):
        self.first_name = first_name
        self.last_name = last_name
        self.phone = phone
        self.email = email
    
    @property
    def label_length(self):
        return len(self.first_name) + len(self.last_name)
    
    def contact(self):
        print(f"Wybieram numer {self.phone} i dzwonię do {self.first_name} {self.last_name}")
    
    def __str__(self):
        return f"{self.first_name} {self.last_name}, tel: {self.phone}, email: {self.email}"

class BusinessContact(BaseContact):
    def __init__(self, position, company, business_phone, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.position = position
        self.company = company
        self.business_phone = business_phone
    
    def contact(self):
        print(f"Wybieram numer {self.business_phone} i dzwonię do {self.first_name} {self.last_name}")
    
    def __str__(self):
        return f"{self.first_name} {self.last_name}, {self.position} w {self.company}, tel. służbowy: {self.business_phone}, email: {self.email}"

def create_contacts(contact_type, count):
    fake = Faker('pl_PL')
    contacts = []
    
    for _ in range(count):
        first_name = fake.first_name()
        last_name = fake.last_name()
        phone = fake.phone_number()
        email = fake.email()
        
        if contact_type == 'base':
            contact = BaseContact(
                first_name=first_name,
                last_name=last_name,
                phone=phone,
                email=email
            )
        elif contact_type == 'business':
            position = fake.job()
            company = fake.company()
            business_phone = fake.phone_number()
            contact = BusinessContact(
                position=position,
                company=company,
                business_phone=business_phone,
                first_name=first_name,
                last_name=last_name,
                phone=phone,
                email=email
            )
        else:
            raise ValueError("Typ kontaktu musi być 'base' lub 'business'")
        
        contacts.append(contact)
    
    return contacts

if __name__ == "__main__":
    print("="*60)
    print("SYSTEM WIZYTÓWEK")
    print("="*60)
    
    print("\n1. Tworzenie wizytówki bazowej:")
    print("-" * 60)
    base_contact = BaseContact(
        first_name="Jan",
        last_name="Kowalski",
        phone="+48 123456789",
        email="jan.kowalski@example.com"
    )
    print(base_contact)
    print(f"Długość etykiety: {base_contact.label_length}")
    base_contact.contact()
    
    print("\n2. Tworzenie wizytówki firmowej:")
    print("-" * 60)
    business_contact = BusinessContact(
        position="Senior Developer",
        company="Tech Solutions Sp. z o.o.",
        business_phone="+48 987654321",
        first_name="Anna",
        last_name="Nowak",
        phone="+48 111222333",
        email="anna.nowak@techsolutions.pl"
    )
    print(business_contact)
    print(f"Długość etykiety: {business_contact.label_length}")
    business_contact.contact()
    
    print("\n3. Testowanie isinstance i issubclass:")
    print("-" * 60)
    print(f"isinstance(base_contact, BaseContact): {isinstance(base_contact, BaseContact)}")
    print(f"isinstance(business_contact, BaseContact): {isinstance(business_contact, BaseContact)}")
    print(f"isinstance(business_contact, BusinessContact): {isinstance(business_contact, BusinessContact)}")
    print(f"isinstance(base_contact, BusinessContact): {isinstance(base_contact, BusinessContact)}")
    print(f"issubclass(BusinessContact, BaseContact): {issubclass(BusinessContact, BaseContact)}")
    
    print("\n4. Generowanie losowych wizytówek bazowych:")
    print("-" * 60)
    base_contacts = create_contacts('base', 3)
    for contact in base_contacts:
        print(contact)
        contact.contact()
        print()
    
    print("\n5. Generowanie losowych wizytówek firmowych:")
    print("-" * 60)
    business_contacts = create_contacts('business', 3)
    for contact in business_contacts:
        print(contact)
        contact.contact()
        print()
    
    print("="*60)
    print("KONIEC")
    print("="*60)
