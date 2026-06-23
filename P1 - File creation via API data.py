import requests
def get_users():
    responses =requests.get(
        "https://jsonplaceholder.typicode.com/users"
    )
    return responses.json()
users= get_users()


with open("user_info23.txt", "w") as file:
    for user in users:
        file.write(
            "Name: " + user["name"] + "\n"
        )
        file.write(
            "email: " +     user["email"] + "\n"
        )
        file.write(
            ".....................\n"
        )
print("report generated")

"""
Psedo Code 

1. Import requests library.

2. Define a function called get_users().

3. Inside the function:
    a. Call the external API using requests.get().
    b. Store the API response in a variable called response.
    c. Convert the response into JSON format.
    d. Return the JSON data.

4. Call get_users() and store the returned data in a variable called users.

5. Display the total number of users.

6. Create a report file.

7. Loop through each user record.

8. For each user:
    a. Extract name.
    b. Extract email.
    c. Write the information into the report file.

9. Close the file.

10. Display "Report Generated Successfully".
"""