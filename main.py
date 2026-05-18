from abc import ABC, abstractmethod
from datetime import datetime


# -----------------------------
# Log function
# -----------------------------
def write_log(message):
    with open("system_logs.txt", "a", encoding="utf-8") as file:
        date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        file.write(f"[{date}] {message}\n")


# -----------------------------
# Custom exceptions
# -----------------------------
class ClientError(Exception):
    pass


class ServiceError(Exception):
    pass


class ReservationError(Exception):
    pass


# -----------------------------
# Abstract base class
# -----------------------------
class Entity(ABC):

    @abstractmethod
    def show_information(self):
        pass


# -----------------------------
# Client class
# -----------------------------
class Client(Entity):

    def __init__(self, name, document, email):
        if not name:
            raise ClientError("Client name cannot be empty.")

        if not document or not document.isdigit():
            raise ClientError("Client document must contain only numbers.")

        if "@" not in email:
            raise ClientError("Client email is not valid.")

        self.__name = name
        self.__document = document
        self.__email = email

    def show_information(self):
        return f"Client: {self.__name} | Document: {self.__document} | Email: {self.__email}"

    def get_name(self):
        return self.__name

    def get_document(self):
        return self.__document

    def get_email(self):
        return self.__email


# -----------------------------
# Abstract service class
# -----------------------------
class Service(ABC):

    def __init__(self, service_name, base_price):
        if base_price <= 0:
            raise ServiceError("Base price must be greater than zero.")

        self.service_name = service_name
        self.base_price = base_price
        self.available = True

    @abstractmethod
    def calculate_cost(self, tax=0, discount=0):
        pass

    @abstractmethod
    def service_description(self):
        pass

    def validate_service(self):
        if not self.available:
            raise ServiceError(f"The service {self.service_name} is not available.")


# -----------------------------
# Room reservation service
# -----------------------------
class RoomReservation(Service):

    def __init__(self, hours):
        super().__init__("Room Reservation", 50000)

        if hours <= 0:
            raise ServiceError("Room reservation hours must be greater than zero.")

        self.hours = hours

    def calculate_cost(self, tax=0, discount=0):
        subtotal = self.base_price * self.hours
        total = subtotal + (subtotal * tax) - discount

        if total < 0:
            raise ServiceError("The final cost cannot be negative.")

        return total

    def service_description(self):
        return f"Room reservation for {self.hours} hours."


# -----------------------------
# Equipment rental service
# -----------------------------
class EquipmentRental(Service):

    def __init__(self, days):
        super().__init__("Equipment Rental", 35000)

        if days <= 0:
            raise ServiceError("Equipment rental days must be greater than zero.")

        self.days = days

    def calculate_cost(self, tax=0, discount=0):
        subtotal = self.base_price * self.days
        total = subtotal + (subtotal * tax) - discount

        if total < 0:
            raise ServiceError("The final cost cannot be negative.")

        return total

    def service_description(self):
        return f"Equipment rental for {self.days} days."


# -----------------------------
# Specialized advisory service
# -----------------------------
class SpecializedAdvisory(Service):

    def __init__(self, sessions):
        super().__init__("Specialized Advisory", 80000)

        if sessions <= 0:
            raise ServiceError("Advisory sessions must be greater than zero.")

        self.sessions = sessions

    def calculate_cost(self, tax=0, discount=0):
        subtotal = self.base_price * self.sessions
        total = subtotal + (subtotal * tax) - discount

        if total < 0:
            raise ServiceError("The final cost cannot be negative.")

        return total

    def service_description(self):
        return f"Specialized advisory with {self.sessions} session(s)."


# -----------------------------
# Reservation class
# -----------------------------
class Reservation:

    def __init__(self, client, service, duration):
        if client is None:
            raise ReservationError("Reservation must have a valid client.")

        if service is None:
            raise ReservationError("Reservation must have a valid service.")

        if duration <= 0:
            raise ReservationError("Reservation duration must be greater than zero.")

        self.client = client
        self.service = service
        self.duration = duration
        self.status = "Pending"

    def confirm_reservation(self):
        try:
            self.service.validate_service()
            self.status = "Confirmed"
            write_log(f"Reservation confirmed for {self.client.get_name()}.")
            return "Reservation confirmed successfully."

        except ServiceError as error:
            write_log(f"Reservation confirmation error: {error}")
            raise ReservationError("The reservation could not be confirmed.") from error

    def cancel_reservation(self):
        if self.status == "Cancelled":
            raise ReservationError("The reservation is already cancelled.")

        self.status = "Cancelled"
        write_log(f"Reservation cancelled for {self.client.get_name()}.")
        return "Reservation cancelled successfully."

    def process_reservation(self):
        try:
            if self.status != "Confirmed":
                raise ReservationError("Only confirmed reservations can be processed.")

            cost = self.service.calculate_cost(tax=0.19, discount=10000)

        except ReservationError as error:
            write_log(f"Reservation process error: {error}")
            return f"Error: {error}"

        except ServiceError as error:
            write_log(f"Service cost error: {error}")
            return f"Error: {error}"

        else:
            write_log(f"Reservation processed for {self.client.get_name()}.")
            return (
                f"Reservation processed | "
                f"Client: {self.client.get_name()} | "
                f"Service: {self.service.service_name} | "
                f"Cost: ${cost:.0f} | "
                f"Status: {self.status}"
            )

        finally:
            write_log("Reservation process finished.")


# -----------------------------
# System manager class
# -----------------------------
class ManagementSystem:

    def __init__(self):
        self.clients = []
        self.services = []
        self.reservations = []

    def add_client(self, client):
        self.clients.append(client)
        write_log(f"Client added: {client.get_name()}.")

    def add_service(self, service):
        self.services.append(service)
        write_log(f"Service added: {service.service_name}.")

    def add_reservation(self, reservation):
        self.reservations.append(reservation)
        write_log(f"Reservation added for: {reservation.client.get_name()}.")

    def show_clients(self):
        for client in self.clients:
            print(client.show_information())

    def show_services(self):
        for service in self.services:
            print(service.service_description())


# -----------------------------
# Safe execution helper
# -----------------------------
def run_operation(number, description, function):
    print(f"\nOperation {number}: {description}")

    try:
        result = function()

    except Exception as error:
        write_log(f"Operation {number} failed: {error}")
        print(f"Operation failed: {error}")

    else:
        if result is not None:
            print(result)
        write_log(f"Operation {number} completed successfully.")

    finally:
        print("Operation finished.")


# -----------------------------
# Main simulation
# -----------------------------
system = ManagementSystem()

print("SOFTWARE FJ - CLIENTS, SERVICES AND RESERVATIONS SYSTEM")
print("-------------------------------------------------------")

# Operation 1: valid client
def operation_1():
    client = Client("Juan Gabriel Ordonez", "123456", "juan@gmail.com")
    system.add_client(client)
    return client.show_information()


# Operation 2: invalid client
def operation_2():
    client = Client("", "78910", "client@gmail.com")
    system.add_client(client)


# Operation 3: invalid email
def operation_3():
    client = Client("Laura Perez", "98765", "lauragmail.com")
    system.add_client(client)


# Operation 4: valid room service
def operation_4():
    service = RoomReservation(3)
    system.add_service(service)
    return service.service_description()


# Operation 5: invalid room service
def operation_5():
    service = RoomReservation(0)
    system.add_service(service)


# Operation 6: valid equipment service
def operation_6():
    service = EquipmentRental(2)
    system.add_service(service)
    return service.service_description()


# Operation 7: valid advisory service
def operation_7():
    service = SpecializedAdvisory(1)
    system.add_service(service)
    return service.service_description()


# Operation 8: successful reservation
def operation_8():
    client = system.clients[0]
    service = system.services[0]

    reservation = Reservation(client, service, 3)
    system.add_reservation(reservation)

    print(reservation.confirm_reservation())
    return reservation.process_reservation()


# Operation 9: failed reservation without confirmation
def operation_9():
    client = system.clients[0]
    service = system.services[1]

    reservation = Reservation(client, service, 2)
    system.add_reservation(reservation)

    return reservation.process_reservation()


# Operation 10: invalid reservation duration
def operation_10():
    client = system.clients[0]
    service = system.services[2]

    reservation = Reservation(client, service, 0)
    system.add_reservation(reservation)


# Operation 11: unavailable service
def operation_11():
    client = system.clients[0]
    service = system.services[2]
    service.available = False

    reservation = Reservation(client, service, 1)
    system.add_reservation(reservation)

    return reservation.confirm_reservation()


# Operation 12: show saved data
def operation_12():
    print("\nRegistered clients:")
    system.show_clients()

    print("\nRegistered services:")
    system.show_services()


run_operation(1, "Register a valid client", operation_1)
run_operation(2, "Register an invalid client without name", operation_2)
run_operation(3, "Register a client with invalid email", operation_3)
run_operation(4, "Create a valid room reservation service", operation_4)
run_operation(5, "Create an invalid room reservation service", operation_5)
run_operation(6, "Create a valid equipment rental service", operation_6)
run_operation(7, "Create a valid specialized advisory service", operation_7)
run_operation(8, "Create and process a successful reservation", operation_8)
run_operation(9, "Try to process a reservation without confirmation", operation_9)
run_operation(10, "Create a reservation with invalid duration", operation_10)
run_operation(11, "Try to confirm a reservation with unavailable service", operation_11)
run_operation(12, "Show registered clients and services", operation_12)

print("\nSimulation finished. Check the file system_logs.txt for logs.")