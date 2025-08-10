# Voter Portal
## Get Started
1. Have `Git` installed on your computer.
2. Have `Python` installed on your computer.
3. Pull this repo from GitHub
4. Create a virtual environment for the project.
5. Activate the virtual environment.
6. Install the requirements in the virtual environment via `pip install -r requirements.txt`
7. Run the command `python manage.py migrate`
8. Start your local server via `python manage.py runserver`

## Creating a user
Send a POST request to http://127.0.0.1:8000/api/voters/ with the following fields
```
{
    "first_name": "",
    "middle_name": "",
    "surname": "",
    "vin": "",
    "ban": ""
}
```

And that will create your user and store it in the backend.