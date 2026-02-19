class FlatIterator:

    def __init__(self, list_of_list):
        self.list_of_list = list_of_list
        self.main_list = []

    def __iter__(self):
        self.main_list = [iter(self.list_of_list)] # создаем итератор из объектов
        return self
    
    def __next__(self):
        while self.main_list: # до тех пор пока итераторы 
            try:
                item = next(self.main_list[-1]) # пытаемся получить след элемент
            except StopIteration:
                self.main_list.pop() # если кончились то удаляем
                continue

            if isinstance(item, list):
                self.main_list.append(iter(item)) # если элемент список добавляем его в Мэйнлист
            else:
                return item # если элемент НЕ список то возвращаем его
        raise StopIteration

def test_3():

    list_of_lists_2 = [
        [['a'], ['b', 'c']],
        ['d', 'e', [['f'], 'h'], False],
        [1, 2, None, [[[[['!']]]]], []]
    ]

    for flat_iterator_item, check_item in zip(
            FlatIterator(list_of_lists_2),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None, '!']
    ):

        assert flat_iterator_item == check_item

    assert list(FlatIterator(list_of_lists_2)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None, '!']


if __name__ == '__main__':
    test_3()