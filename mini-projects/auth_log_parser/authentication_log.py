with open("auth_events.txt", mode="r") as file:
    contents = file.read()
    

username= input("Enter Username: ")
def authentication_log(username, file_content):
    matched_data= []
    username_matched= []    
    entry= []
    list_file_content= file_content.split("\n")
    for each_log_entry in list_file_content:
        target = "FAILED_LOGIN"
        matching_up= target in each_log_entry
        if matching_up == True:
            matched_data.append(each_log_entry)
    for check_username_in_each_log_entry in matched_data:
        target= username
        matching_username_in_each_log_entry= target in check_username_in_each_log_entry
        if matching_username_in_each_log_entry==True:
            username_matched.append(check_username_in_each_log_entry.split("source_ip="))
    username_length= len(username_matched)
    if username_length== 0:
        print(f"Wrong Input")
    elif username_length<=1:
        entry.append(username_matched[0][1])
    else:
        while username_length> 0:
            entry.append(username_matched[1-(username_length+1)][1])
            username_length-=1        
    string_username= ""
    for ip_entry in entry:
        string_username+= f"{ip_entry} \n"
    return f"Username: {username}\nFailed Login Attempts:\n\n{string_username} \n\n Total Failed Login Attempts: {len(username_matched)}"

print(authentication_log(username, file_content= contents))