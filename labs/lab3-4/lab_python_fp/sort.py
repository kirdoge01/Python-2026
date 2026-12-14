if __name__ == "__main__":
    source = [12, -4, 0, -12, 3, 4]
    print(sorted(source, key=lambda value: abs(value), reverse=True))
    print(sorted(source, key=abs, reverse=True))
