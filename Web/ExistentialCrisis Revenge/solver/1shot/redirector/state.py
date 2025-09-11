from collections import defaultdict
import string
state = {
    "webhook": "http://0.tcp.ap.ngrok.io:12692",
    "pos": "%5E_%5E",
    "list_char": [],
    "all_char": string.ascii_lowercase,
    "char_try_now": "",
    "all_char_arr": list(string.ascii_lowercase),
    "founded": defaultdict(str),
    "process": defaultdict(int)
}

# a
# d
# m
# i
# n
# k
# l
# u