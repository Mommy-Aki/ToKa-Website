

with open("./preview.bmp", "rb") as Img:
    ImgBin = Img.read()

with open("./Test.bmp", "wb") as NewImage:
    NewImage.write(ImgBin)