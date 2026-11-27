class TestList:
    def __init__(self, items):
        self.items = items

    def __getitem__(self, index):
        return self.items[index]

    def __len__(self):
        return len(self.items)

test_list = TestList(["A", "B", "C", "D", "E"])
print(len(test_list))
print(test_list[2])
