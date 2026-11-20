Følgende Python-kode er gitt.

```python
import numpy as np

n = 40
x = np.linspace(1, 3, n + 1)
h = x[1] - x[0]
y = np.log(x)/x
S = h*(np.sum(y) - (y[0] + y[-1])/2)
```

Hvilken metode bruker koden, og hva approksimerer $S$? (Her er $y_i = y[i]$, $i = 0, 1, dots, n$.)

#set enum(numbering: "(A)")
+ Venstre endepunktsmetode for $display(integral_1^3 (ln x)/x dif x)$.
+ Midtpunktmetoden for $display(integral_1^3 (ln x)/x dif x)$.
+ Høyre endepunktsmetode for $display(integral_1^3 (ln x)/x dif x)$.
+ Trapesmetoden for $display(integral_1^3 (ln x)/x dif x)$.
+ Ingen av metodene over: $S = h(y_1 + y_2 + dots.c + y_(n-1))$, altså bare de indre punktene, siden endepunktene trekkes fra.
