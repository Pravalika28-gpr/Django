#pip
'''import qrcode
img = qrcode.make('www.amazon.in')
type(img)  # qrcode.image.pil.PilImage
img.save("amazon.png")
'''
#exception handling
'''
try:
    print(10/0)
except ZeroDivisionError:
    print('an error occurred')
'''
try:
    print(10 + '10')
    print(10/0)
except ZeroDivisionError as error:
    print(f'an error occured: {error}')
except TypeError as error:
    print(f'an error occured: {error}')
    





