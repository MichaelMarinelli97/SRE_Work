def check_status(code):
    status_codes = {
        "200":"OK",
        "500":"Server Error",
    }

    if code in status_codes:
        print(status_codes[code])
    else:
        print("Unknown")


cStatus = input("What is the server status? \n")
check_status(cStatus)     