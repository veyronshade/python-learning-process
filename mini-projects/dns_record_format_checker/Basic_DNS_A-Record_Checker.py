def check_dns_record(record):
    split_record = record.split()
    if len(split_record) != 3:
        return False
    else:
        if split_record[0] == "A":
            ip_digits= split_record[2]
            split_ip_digits = ip_digits.split(".")
            if len(split_ip_digits) == 4:
                print(split_ip_digits)
#                 octet_1 = split_ip_digits[0]
#                 octet_2 = split_ip_digits[1]
#                 octet_3 = split_ip_digits[2]
#                 octet_4 = split_ip_digits[3]
#                 if octet_1.isdigit():
#                     if octet_2.isdigit():
#                         if octet_3.isdigit():
#                             if octet_4.isdigit():
#                                 if 0 <= int(octet_1) <= 255:
#                                     if 0 <= int(octet_2) <= 255:
#                                         if 0 <= int(octet_3) <= 255:
#                                             if 0 <= int(octet_4) <= 255:
#                                                 return True
#                                             else:
#                                                 return False
#                                         else:
#                                             return False
#                                     else:
#                                         return False
#                                 else:
#                                     return False
#                             else:
#                                 return False
#                         else:
#                             return False
#                     else:
#                         return False
#                 else:
#                     return False
#             else:
#                 return False
#         else:
#             return False
        
    

# check_0 = check_dns_record(record= "A example.com 192.168.1.10")
# check_1 = check_dns_record(record= "A example.com 999.168.1.10")
# check_2 = check_dns_record(record= "A example.com 192.168.1")
# check_3 = check_dns_record(record= "A example.com")
# check_4 = check_dns_record(record= "B example.com 192.168.1.10")
# print(check_0, check_1, check_2, check_3, check_4)
check_0 = check_dns_record(record= "A example.com 192.168.1.10")
print(check_0)