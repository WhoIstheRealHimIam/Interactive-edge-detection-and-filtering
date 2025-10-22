import cv2
import numpy as np
import matplotlib.pyplot as plt


def display_image(title,image):
    plt.figure(figsize=(8,8))
    if len(image.shape)==2:
        plt.imshow(image,cmap='gray')

    else:
        plt.imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))

    plt.title(title)
    plt.axis('off')
    plt.show()


def IED(image_path):
    image=cv2.imread(image_path)
    if image is None:
        print("Error: Image not found")
        return
    
    gray_image = cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
    display_image("orignal grayscale image", gray_image)

    print("Select an option")
    print("1. Soble edge detection")
    print("2. Canny edge detection")
    print("3. Laplacian edge detection")
    print("4. Gaussian smoothing")
    print("5. Median Filtering")
    print("6. Exit")


    while True:
        choice = input("Choose your option(1-6): ")

        if choice=="1":
            Sobelx=cv2.Sobel(gray_image, cv2.CV_64F,1,0,ksize=3)
            Sobely=cv2.Sobel(gray_image, cv2.CV_64F,0,1,ksize=3)
            CS = cv2.bitwise_or(Sobelx.astype(np.uint8), (Sobely.astype(np.uint8)))
            display_image("Soble edge detection : ", CS)
        
        elif choice=="2":
            print("Adjust treshholds:")
            upperth = int(input("Enter Upper threshold value"))
            lowerth = int(input("Enter lower treshold value"))
            edges= cv2.Canny(gray_image,lowerth,upperth)
            display_image("Canny edge detection : ", edges)

        elif choice=="3":
            laplacian = cv2.Laplacian(gray_image, cv2.CV_64F)
            display_image("Laplacian edge detection: ",np.abs(laplacian).astype(np.uint8))

        elif choice=="4":
            print("Print kernel size for Gaussian blur: ")
            kernel_size=int(input("Enter kernel size(odd number)"))
            blurred = cv2.GaussianBlur(image, (kernel_size, kernel_size), 0)
            display_image("Gaussian smoothed image", blurred)

        elif choice=="5":
            print("Tell kernel size for median filtering")
            kernel_size=int(input("Enter kernel size(odd number)"))
            median = cv2.medianBlur(image, kernel_size)
            display_image("Median filtered image", median)

        elif choice=="6":
            print("Exiting...")
            break

        else:
            print("Invalid choice , choose a number 1-6")


IED('example.jpg')

            


      

