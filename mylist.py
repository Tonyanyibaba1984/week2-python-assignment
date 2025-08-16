# mylist.py
def main():
    # 1) Create an empty list
    my_list = []
    print("Start:", my_list)

    # 2) Append 10, 20, 30, 40
    my_list.append(10)
    my_list.append(20)
    my_list.append(30)
    my_list.append(40)
    print("After appends:", my_list)

    # 3) Insert 15 at the second position (index 1, since indexing starts at 0)
    my_list.insert(1, 15)
    print("After insert 15 at index 1:", my_list)

    # 4) Extend with [50, 60, 70]
    my_list.extend([50, 60, 70])
    print("After extend:", my_list)

    # 5) Remove the last element
    removed = my_list.pop()
    print(f"Removed last element ({removed}):", my_list)

    # 6) Sort ascending
    my_list.sort()
    print("After sort:", my_list)

    # 7) Find and print the index of 30
    index_30 = my_list.index(30)
    print("Index of 30:", index_30)

if __name__ == "__main__":
    main()
