marks = [80, 82, 20, 25, 60, 30]

high = []
low = []

for m in marks:
    if m >= 50:
        high.append(m)
    else:
        low.append(m)

print("High group:", high)
print("Low group:", low)