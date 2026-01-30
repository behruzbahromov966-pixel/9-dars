# kichkina_harflar=['a', 'b', 'c']
# kattta_harflar=['A', 'B', 'C']
# harflar=list(map(lambda harf1, harf2: harf1+harf2, kattta_harflar, kichkina_harflar))
# print(harflar)
# harflar=['a', 'b', 'c','A', 'B', 'C']
# katta_harflar=list(filter(str.isupper, harflar))
# kichik_harflar=list(filter(str.islower, harflar))
# print(katta_harflar, kichik_harflar)
programming_languages=[
    1, 'python',
    2, 'c#',
    3, 'c++',
    4, 'java',
]
def check_int(number):
    return type(number) is int
def check_str(el):
    return type(el) is str
numbers=list(filter(check_int, programming_languages))
strings=list(filter(check_str, programming_languages))
print(numbers, strings)