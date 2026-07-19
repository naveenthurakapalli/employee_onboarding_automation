import requests


def create_employee(employee_data):

    url = "https://reqres.in/api/users"

    headers = {
        "x-api-key": "free_user_3GigEsG9kTAuWPJa9JH6atbhtNj"
    }

    response = requests.post(
        url,
        json=employee_data,
        headers=headers
    )

    return response