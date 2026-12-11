


def request_int(prompt,minimum=1,maximum=None,default=None):
   while True:
       text=input(prompt).strip()
       if text == " " and default is not None:
           return default
       try:
           value= int(text)
       except ValueError:
           print(" Bir sayi giriniz: ")
           continue
       if value < minimum or (maximum is not None and value > maximum):
            limit= f"{minimum} ve {maximum} arasi" if maximum else f" en az {minimum}"
            print(f" Sayi {limit} olmalidir.")
            continue
       return value
def ask_color(prompt):
    """"" '255 0 0' veya '255,0,0' gibi bir RGB rengi istenir."""
    while True:
         text=input(prompt).strip().replace(", ","")
         parts= text.split()
         if len(parts) != 3:
            print(" Enter three numbers (RGB),eg.255 0 0")
            continue
         try:
            r,g,b=(int(p)for p in parts)
         except ValueError:
             print(" Sayilar tam sayi olmalidir. ")
             continue
         if not all(0 <= c <= 255 for c in (r , g , b)):
             print("sayilar 0 ve 255 arasi olmalidir")
             continue
         return (r, g, b)




def ask_choice(prompt,options):
    while True:
        text=input(prompt).strip().lower()
        if text in options:
            return text
        print(f" Bir tane seçiniz:  {', '.join(options)}")

def kalp(width,height,heart_color,background):
    """"Görüntünün ortasına yerleştirilmiş, kalp eğrisiyle çizilmiş bir kalp şekli (x ^ 2 + y ^ 2 - 1) ^ 3 - x ^ 2 * y ^ 3 <= 0. """
    size= min(width,height)
    k= 1.3 / (size / 2)
    pixels=[]
    for py in range(height):
        row=[]
        for px in range(width):
            x= (px + 0.5 - width / 2) * k
            y= -(py + 0.5 - height / 2 ) * k + 0.13
            if (x * x + y * y - 1) ** 3 - x * x * y ** 3 <= 0:
                row.append(heart_color)
            else:
                row.append(background)
                pixels.append(row)
        return pixels


def bayrak(width,height,colors,horizontal):
    n = len(colors)
    pixels=[]
    for y in range(height):
        row=[]
        for x in range(width):
            if horizontal:
                index= y * n // height
            else:
                index = x* n // width
            row.append(colors[index])
        pixels.append(row)
    return pixels
def wow(width,height,color1,color2,horizontal):
    pixels = []
    for y in range(height):
        row=[]
        for x in range(width):
            if horizontal:
                t = x / (width - 1) if width > 1 else 0
            else:
                t = y / (height - 1) if height > 1 else 0
                r= round(color1[0] + color2[0] - color1[0] * t)
                g= round(color1[1] + color2[1] - color1[1] * t)
                b= round(color1[2] + color2[2] - color1[2] * t)
                row.append((r, g, b))
        pixels.append(row)
    return pixels

def save_ppm(filename,pixels,scale=1):
    """"Bu kod, piksel ızgarasını bir P3 PPM dosyası olarak yazar ve her pikseli büyüterek daha net bir görüntü haline getirir."""
    height= len(pixels)* scale
    width= len(pixels[0]) * scale


    with open(filename,"w") as file:
         file.write('P3\n')
         file.write(f"{width} {height}\n")
         file.write("255\n")
         for row in pixels:
             line_parts= []
             for r, g, b in row:
                 line_parts.extend([f"{r},{g},{b}\n"] * scale)
             line= " ".join(line_parts)
             for _ in range(scale):
                 file.write(line + "\n")

def main():
    print("=" * 50)
    print(" Pixel Art Generator ")
    print("=" * 50)
    print("1-Kalp")
    print("2-Bayrak")
    print("3-wow")
    choice=request_int("\n Bir desen seçin(1-3): ",1,3)
    width = request_int("Görüntü genişliği (piksel cinsinden): ",1,2000)
    height = request_int("Görüntü yüksekliği (piksel cinsinden): ",1,2000)

    if choice == 1:
        print("\nKalp ve arka plan renklerini girin..")
        c1= ask_color("Kalp renk 1(R G B), eg.220 60 20: ")
        c2= ask_color("Kalp renk 2(R G B): ")
        pixels=kalp(width,height,c1,c2)
        name= "Kalp"

    elif choice == 2:
        count= request_int("\n Bayrak renk: ",2,10)
        colors=[ask_color(f"Renk { i + 1 }: ") for i in range(count)]
        direction = ask_choice("Stripe direction - (h)orizontal or (v)ertical: ", ("h", "v"))
        pixels= bayrak(width,height,colors,direction=="h")
        name= "Bayrak"
    else:
        print("\nBaşlangıc ve bitiş renklerini girin..")
        c1= ask_color("Başlangıc Rengi(R G B) : ")
        c2= ask_color("Son rengi (R G B): ")
        direction = ask_choice("Direction - (h)orizontal or (v)ertical: ", ("h", "v"))
        pixels=wow(width,height,c1,c2,direction=="h")
        name= "Wow"

    scale = request_int("Her pikseli şu faktörle büyütün: [default 1]: ", 1, 50, default=1)

    filename = input(f"Output dosya [default {name}.ppm]: ").strip()
    if filename == "":
        filename = f"{name}.ppm"
    if not filename.lower().endswith(".ppm"):
        filename += ".ppm"

    save_ppm(filename, pixels, scale)
    print(f"\nBitti! '{filename}' kuruldu ({width * scale}x{height * scale} pikseller).")
    print("GIMP, IrfanView veya XnView gibi bir resim görüntüleyici ile açın.")


if __name__ == "__main__":
    main()




