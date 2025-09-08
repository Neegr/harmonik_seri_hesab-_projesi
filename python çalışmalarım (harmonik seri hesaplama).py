print("İlk 10 terimi olan harmonik serinin toplamını hesaplıyorum....")

x = 1
y = 2
harmonik_seri = []

for i in range (2,12):
        if i == 2:
            c = x + x/y
            harmonik_seri.append(c)
        elif i > 2:
            y += 1
            g = x/y
            d = harmonik_seri[-1] + g
            harmonik_seri.append(d)


print(harmonik_seri)
print("İlk 10 terimi olan harmonik serinin toplamı budur:", sum((harmonik_seri)))
















