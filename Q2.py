def analyze_string(S):
    if S == "":
        print("String is empty")
        return

    print("Length :", len(S))
    print("Reverse :", S[::-1])

    vowels = "aeiou"
    count = 0

    for i in S.lower():
     if i in vowels:
      count += 1

    print("Number of vowels :", count)

    for i in range(len(S)):
      print("Character;", S[i],"Positive iondex:", i, "Negative index:", i - len(S))

text = input("Enter a string: ")
analyze_string(text)