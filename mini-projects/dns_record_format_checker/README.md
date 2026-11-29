# 🌐✅ DNS Record Format Checker (Basic A Records)

A beginner Python program that checks whether a simplified DNS A-record string contains three fields in the format A hostname IPv4-address. It checks that the IPv4 address contains four numeric octets, each between 0 and 255, and returns True or False.

## 👨‍💻 Concepts Practised

- Functions, parameters and arguments
- Boolean return values
- String splitting using .split()
- Digit validation using .isdigit()
- Integer conversion
- Nested conditional statements
- Comparison operators
- Debugging and testing

## 🚀 How to Run

``` bash 
python Basic_DNS_A-Record_Checker.py
```

## 🧪Test Cases

| Input | Expected |
| --- | --- |
| `A example.com 192.168.1.10` | `True` |
| `A example.com 999.168.1.10` | `False` |
| `A example.com 192.168.1` | `False` |
| `A example.com` | `False` |
| `B example.com 192.168.1.10` | `False` |

#### Output:
```
True False False False False
```

## ⚠️ Limitations

- Supports only the simplified, uppercase A record format.
- Does not validate hostname syntax or perform live DNS lookups.
- Does not support IPv6, other record types or full DNS zone-file syntax.
