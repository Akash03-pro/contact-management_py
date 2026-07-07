import streamlit as st
import pandas as pd

st.set_page_config(page_title="Contact Management", page_icon="📞")

if "contacts" not in st.session_state:
    st.session_state.contacts = []

st.title("📞 Contact Management System")

menu = st.sidebar.selectbox(
    "Menu",
    ["Add Contact", "View Contacts", "Search Contact", "Update Contact", "Delete Contact"]
)

# ---------------- ADD ----------------

if menu == "Add Contact":

    st.header("Add Contact")

    name = st.text_input("Name")
    phone = st.text_input("Phone")
    email = st.text_input("Email")
    address = st.text_area("Address")

    if st.button("Save"):

        if name and phone:

            contact = {
                "Name": name,
                "Phone": phone,
                "Email": email,
                "Address": address
            }

            st.session_state.contacts.append(contact)

            st.success("Contact Added Successfully")

        else:
            st.error("Name and Phone are required.")

# ---------------- VIEW ----------------

elif menu == "View Contacts":

    st.header("All Contacts")

    if st.session_state.contacts:

        df = pd.DataFrame(st.session_state.contacts)

        df.index = df.index + 1

        st.dataframe(df, use_container_width=True)

    else:
        st.warning("No Contacts Available")

# ---------------- SEARCH ----------------

elif menu == "Search Contact":

    st.header("Search Contact")

    keyword = st.text_input("Enter Name")

    if st.button("Search"):

        result = []

        for contact in st.session_state.contacts:

            if keyword.lower() in contact["Name"].lower():

                result.append(contact)

        if result:

            st.dataframe(pd.DataFrame(result), use_container_width=True)

        else:
            st.error("Contact Not Found")

# ---------------- UPDATE ----------------

elif menu == "Update Contact":

    st.header("Update Contact")

    if st.session_state.contacts:

        names = [c["Name"] for c in st.session_state.contacts]

        selected = st.selectbox("Select Contact", names)

        index = names.index(selected)

        contact = st.session_state.contacts[index]

        name = st.text_input("Name", contact["Name"])
        phone = st.text_input("Phone", contact["Phone"])
        email = st.text_input("Email", contact["Email"])
        address = st.text_area("Address", contact["Address"])

        if st.button("Update"):

            st.session_state.contacts[index] = {
                "Name": name,
                "Phone": phone,
                "Email": email,
                "Address": address
            }

            st.success("Contact Updated Successfully")

    else:
        st.warning("No Contacts Available")

# ---------------- DELETE ----------------

elif menu == "Delete Contact":

    st.header("Delete Contact")

    if st.session_state.contacts:

        names = [c["Name"] for c in st.session_state.contacts]

        selected = st.selectbox("Select Contact", names)

        if st.button("Delete"):

            index = names.index(selected)

            st.session_state.contacts.pop(index)

            st.success("Contact Deleted Successfully")

    else:
        st.warning("No Contacts Available")