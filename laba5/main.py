def get_valid_input():
    start = float(input('Введите начальное значение r: '))
    step = float(input('Введите шаг: '))
    end = float(input('Введите конечное значение r: '))
    
    if start == end:
        while start == end:
            print("Начало и конец не могут совпадать")
            start = float(input('Введите начало области определения: '))
            end = float(input('Введите конец области определения: '))
    
    while step == 0:
        step = float(input('Шаг не может быть нулевым. Введите шаг снова: '))
    
    while (start < end and step < 0) or (start > end and step > 0):
        step = float(input('Некорректный шаг. Введите шаг снова: '))
    
    return start, step, end

def calculate_polynomial(r):
    result = (r ** 7 - 3.5 * r**6 + 4.8462 * r**5 - 3.3654 * r**4 + 
              1.2238 * r**3 - 0.2203 * r**2 + 0.016317 * r - 0.00002914)
    return result

def print_table(start, step, end):
    print('\n' + '-' * 22)
    print(f"|{'r':^10}|{'f(r)':^10}|")
    print('-' * 22)
    
    negative_count = 0
    function_values = []
    num_steps = int((end - start) / step) + 1
    
    for i in range(num_steps):
        r = start + i * step
        if (step > 0 and r > end) or (step < 0 and r < end):
            break
            
        f_r = calculate_polynomial(r)
        print(f'|{r:^10.3f}|{f_r:^10.3f}|')
        
        if f_r < 0:
            negative_count += 1
        function_values.append(f_r)
    
    print('-' * 22)
    print(f'Количество отрицательных значений: {negative_count}')
    return function_values

def create_graph(function_values, start, step):
    ticks = int(input("\nВведите количество засечек (4-8): "))
    if ticks < 4 or ticks > 8:
        print("Ошибка: должно быть от 4 до 8 засечек")
        return
    
    min_val = min(function_values)
    max_val = max(function_values)
    
    print("\nГрафик функции f(r):")
    graph_width = 80
    tick_positions = []
    tick_values = []
    
    for i in range(ticks):
        value = min_val + i * (max_val - min_val) / (ticks - 1)
        position = int(i * (graph_width - 1) / (ticks - 1))
        tick_positions.append(position)
        tick_values.append(f"{value:.2f}")
    
    tick_line = [" "] * (graph_width + 10)
    used_positions = set()
    for pos, val in zip(tick_positions, tick_values):
        current_pos = pos
        while any(abs(current_pos - used) < len(val) for used in used_positions):
            current_pos += 1
        for i, char in enumerate(val):
            if current_pos + i < len(tick_line):
                tick_line[current_pos + i] = char
        used_positions.add(current_pos)
    
    print("r       " + "".join(tick_line))
    print(" " * 8 + "─" * graph_width)
    
    r = start
    for value in function_values:
        position = int((value - min_val) / (max_val - min_val) * (graph_width - 1))
        graph_line = [" "] * graph_width
        
        zero_pos = int((0 - min_val) / (max_val - min_val) * (graph_width - 1))
        if 0 <= zero_pos < graph_width:
            graph_line[zero_pos] = "|"
        
        if 0 <= position < graph_width:
            graph_line[position] = "*"
        
        print(f"{r:6.2f}  │" + "".join(graph_line))
        r += step

def main():
    start, step, end = get_valid_input()
    function_values = print_table(start, step, end)
    
    if function_values:
        create_graph(function_values, start, step)

if __name__ == "__main__":
    main()