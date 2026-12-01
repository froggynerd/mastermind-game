from engine import code_generator
from check import check

code = code_generator()

success = 0
while(success == 0):
    answer = list(map(int, input("Podaj kombinacje 5 cyfr: ").split()))
    f = check(answer, code)
    print(check(answer, code))
    if(0 not in f and 1 not in f):
        print("GRATULACJE ZGADŁEŚ!")
        success = 1
        