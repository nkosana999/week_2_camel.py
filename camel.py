def main():
    word = input("camelCase: ")
    print(f"snake_case: {snake_case(word)}")

def snake_case(name):
    for i in name:
        if i.isupper():
            name = name.replace(i,("_" + i.lower()))
    return name

main()