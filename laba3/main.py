from math import hypot, acos, sin, dist, isclose, asin, degrees

pi = 3.141592653589793238462643383279102884197169399375

def vector_cross_product(x1, y1, x2, y2):
    return x1 * y2 - x2 * y1

def is_point_inside_triangle_vector(x1, y1, x2, y2, x3, y3, px, py):

    cross1 = vector_cross_product(x2 - x1, y2 - y1, px - x1, py - y1) 
    cross2 = vector_cross_product(x3 - x2, y3 - y2, px - x2, py - y2)
    cross3 = vector_cross_product(x1 - x3, y1 - y3, px - x3, py - y3)  
    return (cross1 >= 0 and cross2 >= 0 and cross3 >= 0) or (cross1 <= 0 and cross2 <= 0 and cross3 <= 0)

def find_kxb(p1: tuple, p2: tuple):
    try:
        k = (p2[1] - p1[1]) / (p2[0] - p1[0])
    except:
        k = 0
    b = p1[1] - k*p1[0]
    # def calc_kx(x):
    #     return k*x + b
    return lambda x: k*x + b
# создаем базовый набор функций
def calc_deg(v1, v2):
    # считаем угол между двумя векторами
    try:
        c = ((v1[0]*v2[0] + v1[1]*v2[1]) / 
        ((v1[0] ** 2 + v1[1] ** 2) ** 0.5 * (v2[0] ** 2 + v2[1] ** 2) ** 0.5))
        # print(degrees(acos(c)))
        deg = degrees(acos(c))
        if deg > 90:
            return 180 - deg
        return deg
    except:
        return 'Это не треугольник!'
def is_less_90(degs):
    # является ли треугольник остроугольным + является ли треугольником
    return (all(deg < 90 for deg in degs), isclose(sum(degs), 180.0, rel_tol=1e-2))


def lens_part(v1, v2, v3):
    # считаем длину сторон
    return [hypot(v1[0], v1[1]), hypot(v2[0], v2[1]), hypot(v3[0], v3[1])]


def main():
    try:
        ans = {'Заданная точка принадлежит':False, 
            'Длины сторон':[], 'Остроугольный':False,
            'Наименьшая высота':0, 'Минимальное расстояние от точки до стороны':0}
        #прием входных данных
        x1, y1 = int(input('Введите x1: ')), int(input('Введите y1: '))
        x2, y2 = int(input('Введите x2: ')), int(input('Введите y2: '))
        x3, y3 = int(input('Введите x3: ')), int(input('Введите y3: '))
        x, y = float(input('Введите X: ')), float(input('Введите Y: '))
        print()
        v1 = (x2 - x1, y2 - y1)
        v2 = (x2 - x3, y2 - y3)
        v3 =  (x1 - x3, y1 - y3)
        data = [find_kxb(v1, v2), find_kxb(v2, v3), find_kxb(v1, v3)]
        degs = [calc_deg(v1, v2), calc_deg(v3, v1), calc_deg(v3, v2)]
        is_triangle = is_less_90(degs)

        if not(is_triangle[1]):
            return f'Это не треугольник! {(sum(degs))}'
        
        ans['Длины сторон'] += sorted(lens_part(v1, v2, v3))
        s_two = max(ans['Длины сторон'][0] * ans['Длины сторон'][1],
                ans['Длины сторон'][0] * ans['Длины сторон'][1]) * sin(calc_deg(v1, v2))
        ans['Остроугольный'] = is_triangle[0]
        ans['Наименьшая высота'] = min(s_two / h for h in ans['Длины сторон'])
        ans['Заданная точка принадлежит'] = is_point_inside_triangle_vector(x1, y1, x2, y2, x3, y3, x, y)
        l = []
        for f in data:
            l.append(dist((x, y), (x, f(x))))
        l = min(st for st in l if st != 0)
        ans['Минимальное расстояние от точки до стороны'] =l

        return ans
    except:
        return 'Это не треугольник'


if __name__ == '__main__':
    ans = main()
    if type(ans) != str:
        for (i, (key, value)) in enumerate(ans.items()):
            print(f'{i}. {key}: {value}')
    else:
        print(ans)