import requests
import json

# Define the API endpoint and parameters
api_url = "https://us-west1.cloud.twistlock.com/app4panwdev-1234/api/v1/images?limit=100&offset=0"
output_file = "file1-100.json"

try:
    # make a GET request to the API
    response = requests.get(api_url)

    # Raise an exception for bad status code(4xx or 5xx)
    response.raise_for_status()

    # Get the JSON data from the response
    data = response.json()

    # Write the JSON datat to a file
    with open(output_file, 'w') as f:
        json.dump(data, f, indent=4)

    print(f"Successfully downloaded data and saved the {output_file}")

except requests.exceptions.RequestException as e:
    print(f"An error occurred: {e}")

"""
How the Script Works
Import Libraries: We import requests to make the HTTP request and json to handle the JSON data.

Define Variables: We set the api_url to the GitHub API endpoint we want to access and output_file to the desired name for our saved file.

Make the Request: requests.get(api_url) sends a GET request to the specified URL. The response object contains the server's response.

Error Handling: response.raise_for_status() is a good practice that will automatically raise an HTTPError if the response was an error (e.g., 404 Not Found, 500 Server Error). The try...except block catches this and any other requests related errors.

Process the Data: response.json() parses the JSON content from the response body into a Python dictionary or list.

Save to File: The with open(...) statement opens a file in write mode ('w'). json.dump() then writes the Python data to the file, and indent=4 formats it to be more readable.
"""


