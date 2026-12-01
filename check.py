def check(answer, code):
    f = [0]*4
    for i in range(len(answer)):
        if(answer[i] in code):
            if(answer[i] == code[i]):
                f[i] += 2
            else:
                f[i] += 1
    return f