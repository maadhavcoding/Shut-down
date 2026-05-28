def shutdown(option="No", user="User"):
    if option == "Yes":
        print("Shutting down")
    elif option == "No":
        print("Abort shut down")
    else:
        print("Sorry")

shutdown("No")