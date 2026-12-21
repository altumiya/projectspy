class ContactNode:
    """Represents a single contact node in the BST (pointer-based like a linked list)."""
    def __init__(self, name, phone, email=""):
        self.name = name
        self.phone = phone
        self.email = email
        self.left = None
        self.right = None


class ContactManagerBST:
    def __init__(self):
        self.root = None

    def add_contact(self, name, phone, email=""):
        self.root = self._insert(self.root, name.strip(), phone.strip(), email.strip())

    def _insert(self, node, name, phone, email):
        if node is None:
            return ContactNode(name, phone, email)

        if name.lower() < node.name.lower():
            node.left = self._insert(node.left, name, phone, email)
        elif name.lower() > node.name.lower():
            node.right = self._insert(node.right, name, phone, email)
        else:
            node.phone = phone
            node.email = email
            print(f"Updated existing contact: {name}")
        return node

    def search_contact(self, name):
        return self._search(self.root, name.strip().lower())

    def _search(self, node, target_name):
        if node is None:
            return None
        current_name = node.name.lower()
        if target_name == current_name:
            return node
        elif target_name < current_name:
            return self._search(node.left, target_name)
        else:
            return self._search(node.right, target_name)

    def delete_contact(self, name):
        self.root, deleted = self._delete(self.root, name.strip().lower())
        return deleted

    def _delete(self, node, target_name):
        if node is None:
            return None, False

        current_name = node.name.lower()
        if target_name < current_name:
            node.left, deleted = self._delete(node.left, target_name)
            return node, deleted
        elif target_name > current_name:
            node.right, deleted = self._delete(node.right, target_name)
            return node, deleted
        else:
            if node.left is None:
                return node.right, True
            if node.right is None:
                return node.left, True

            successor = self._find_min(node.right)
            node.name, node.phone, node.email = successor.name, successor.phone, successor.email
            node.right, _ = self._delete(node.right, successor.name.lower())
            return node, True

    def _find_min(self, node):
        while node.left is not None:
            node = node.left
        return node

    def display_contacts(self):
        contacts = []
        self._inorder(self.root, contacts)
        if not contacts:
            print("\nContact list is empty.")
            return

        print("\n" + "=" * 62)
        print(f"{'NAME':<20} {'PHONE':<16} {'EMAIL':<24}")
        print("=" * 62)
        for contact in contacts:
            print(f"{contact.name:<20} {contact.phone:<16} {contact.email:<24}")
        print("=" * 62)

    def _inorder(self, node, result):
        if node is not None:
            self._inorder(node.left, result)
            result.append(node)
            self._inorder(node.right, result)


def main():
    manager = ContactManagerBST()

    while True:
        print("\n--- BST Contact Manager ---")
        print("1. Add Contact")
        print("2. Search Contact")
        print("3. Delete Contact")
        print("4. Display All Contacts (Alphabetical)")
        print("5. Exit")

        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            name = input("Name: ")
            phone = input("Phone: ")
            email = input("Email (optional): ")
            manager.add_contact(name, phone, email)
            print(f"Contact '{name}' saved.")

        elif choice == "2":
            name = input("Enter name to search: ")
            contact = manager.search_contact(name)
            if contact:
                print(f"Found -> {contact.name} | Phone: {contact.phone} | Email: {contact.email}")
            else:
                print(f"Contact '{name}' not found.")

        elif choice == "3":
            name = input("Enter name to delete: ")
            if manager.delete_contact(name):
                print(f"Contact '{name}' deleted.")
            else:
                print(f"Contact '{name}' not found.")

        elif choice == "4":
            manager.display_contacts()

        elif choice == "5":
            print("Exiting Contact Manager.")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()