print('\n'.join(''.join('#' if abs((lambda c:(lambda z:[z:=z*z+c for _ in range(25)][-1])(0j))(complex(x/30-2,y/12-1)))<2 else ' ' for x in range(60)) for y in range(24)))
