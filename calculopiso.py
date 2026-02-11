from basecalcpiso import retangulo

import math

while True:
    piso_a = float(input('Informe em cm tamanho de um lado do piso: '))
    piso_b = float(input('Informe em cm tamanho do outro lado do piso: '))

    piso = retangulo(piso_a, piso_b)

    az_a = float(input('Informe em cm o tamanho de um lado do azulejo: '))
    az_b = float(input('Informe em cm o tamanho do outro lado do azulejo: '))

    azulejo = retangulo(az_a, az_b)

    area_piso= piso.area()
    area_az = azulejo.area()

    qntd_az= area_piso/area_az

    if area_piso% area_az == 0:
        print(f'A quantidade exata de azuleijo para preecher o piso é de {qntd_az}.')
    else:
        print(f'A quantidade minima de azuleijo para preencher o piso é de {math.ceil(area_az)}.')

