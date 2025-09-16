from pyscript import display, document
def area_trapezoid(e):
    base1 = float(document.getElementById('base1').value)
    base2 = float(document.getElementById('base2').value)
    height  = float(document.getElementById('height').value)
    area = ((base1+base2)/2*height)
    
    display(f'The area of the trapezoid is {area}')
