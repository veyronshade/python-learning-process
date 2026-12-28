with open("router_config.txt", mode= "r") as file:
    config_content= file.read()
    list_each_lines = config_content.split("\n")
    list_ip = []
    for each_line in list_each_lines:
        target = "IP address"
        matching_details = target in each_line
        if matching_details == True:
            list_required_line= each_line.split(" ")
            required_ip= list_required_line[2]
            list_ip.append(required_ip)
    
    statement= ""
    for each_ip in list_ip:
        statement+= f"\n{each_ip}"
print(f"IPv4 Address Found: \n{statement}")
