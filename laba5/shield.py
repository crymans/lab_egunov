def get_valid_input():
    start = float(input('Введите начальное значение x: '))
    step = float(input('Введите шаг: '))
    end = float(input('Введите конечное значение x: '))
    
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

def calculate_function(x):
    return -x**2 + 4

def create_graph(start, step, end):
    x_values = []
    function_values = []
    
    num_steps = int((end - start) / step) + 1
    
    for i in range(num_steps):
        x = start + i * step
        if (step > 0 and x > end) or (step < 0 and x < end):
            break
            
        f_x = calculate_function(x)
        x_values.append(x)
        function_values.append(f_x)
    
    min_val = min(function_values)
    max_val = max(function_values)
    
    min_index = function_values.index(min_val)
    max_index = function_values.index(max_val)
    min_x = x_values[min_index]
    max_x = x_values[max_index]
    graph_width = 80
    print("\nГрафик функции f(x) = -x² + 4:")
    print("─" * (graph_width + 10))
    
    zero_pos = None
    if min_val <= 0 <= max_val:
        zero_pos = int((0 - min_val) / (max_val - min_val) * (graph_width - 1))
    
    for i, (x, value) in enumerate(zip(x_values, function_values)):
        position = int((value - min_val) / (max_val - min_val) * (graph_width - 1))
        
        graph_line = [" "] * graph_width
        
        if zero_pos is not None and 0 <= zero_pos < graph_width:
            graph_line[zero_pos] = "|"
        
        if 0 <= position < graph_width:
            graph_line[position] = "*"
        
        print(f"x={x:5.2f} │" + "".join(graph_line))
    
    print("─" * (graph_width + 10))
    
    if zero_pos is not None:
        zero_label = " " * (10 + zero_pos) + "0"
        print(zero_label)

def main():
    start, step, end = get_valid_input()
    create_graph(start, step, end)

if __name__ == "__main__":
    main()