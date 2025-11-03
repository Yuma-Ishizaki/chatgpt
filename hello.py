# あいさつ表示
if False:
    print('あいさつプログラム！')

# おみくじプログラム

    import random
    kuji=['大吉','中吉','吉']
    print(random.choice(kuji))

# bmi計算

    h=float(input('身長なんcmですか？'))/100
    w=float(input('体重なんkgですか？'))
    bmi=w/(h*h)
    print('あなたのBMI値は、',bmi,'です。')

# turtle picture

    from turtle import*
    shape('turtle')
    for i in range(4):
        forward(100)
        left(90)
    done()

    a='100'+'200'
    print(a)

# おみくじ関数

    import random
    def omikuji():
        kuji=['daikiti','syoukiti']
        return random.choice(kuji)
    print(omikuji())
    
# こんちはアプリ

    import tkinter as tk
    def dispLabel():
        lbl.configure(text='こんちは')
    root=tk.Tk()
    root.geometry('200x100')
    lbl=tk.Label(text='LABEL')
    btn=tk.Button(text='push',command=dispLabel)
    lbl.pack()
    btn.pack()
    tk.mainloop()

#おみくじアプリ
    
    import tkinter as tk
    import random
    def displabel():
        kuji=['dai','tyuu','syou']
        lbl.configure(text=random.choice(kuji))
    root=tk.Tk()
    root.geometry('200x100')
    lbl=tk.Label(text='LABEL')
    btn=tk.Button(text='push',command=displabel)
    lbl.pack()
    btn.pack()
    tk.mainloop()

# 機械学習
    import sklearn.datasets
    digits=sklearn.datasets.load_digits()
    print('データの個数=',len(digits.images))
    print('画像データ=',digits.images[0])
    print('何の数字か=',digits.images[0])



    import sklearn.datasets
    import matplotlib.pyplot as plt
    digits=sklearn.datasets.load_digits()
    plt.imshow(digits.images[0],cmap='Greys')
    plt.show()



import sklearn.datasets
import matplotlib.pyplot as plt
digits=sklearn.datasets.load_digits()
for i in range(50):
    plt.subplot(5,10,i+1)
    plt.axis('off')
    plt.title(digits.target[i])
    plt.imshow(digits.images[i],cmap='Greys')
plt.show()



import sklearn.datasets
import sklearn.svm
import PIL.Image
import numpy

def imageToData(filename):
    grayImage=PIL.Image.open(filename).convert('L')
    grayImage=grayImage.resize((8,8),PIL.Image.Resampling.LANCZOS)

    numImage=numpy.asarray(grayImage,dtype=float)
    numImage=16-numpy.floor(17*numImage/256)
    numImage=numImage.flatten()

    return numImage

def predictDigits(data):
    digits=sklearn.datasets.load_digits()
    clf=sklearn.svm.SVC(gamma=0.001)
    clf.fit(digits.data,digits.target)
    n=clf.predict([data])
    print('予測=',n)

data=imageToData('2.png')

predictDigits(data)























    
