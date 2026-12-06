print('\n'.join(''.join('#' if abs((lambda c:(lambda z:[z:=z*z+c for _ in range(40)][-1])(0j))(complex(x/40-2,y/15-1)))<2 else ' ' for x in range(80)) for y in range(30)))
