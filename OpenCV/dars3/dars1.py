#import numpy as np
# import cv2
#
# filename = 'panda.jpg'
# image_path = r'panda.jpg'
# #img = o'zgaruvchi nomi
# # cv2 = kutibxona
# #imread = kutibxonani ichidan keladigan funksiya
# img = cv2.imread(filename, 1)  # Read the image  (rasmni o'qiydi, ranglarni load qilib oladi)
#
# cv2.imshow('Panda', img)  # Display the image (rasmni display qilib beradi)
# cv2.waitKey(0)  # Wait for a key press # bu o'chirish uchun random tuga bosiladi o'chadi
# cv2.destroyAllWindows()  # Close all OpenCV windows (bu ko'rsatilayotgan oynani yopadi)


#-----------------------------------------------------------------------------------------------#
#2-qadam imwrite()

# import numpy as np
# import cv2
# # Load an color image in grayscale
# img = cv2.imread('panda.jpg',0)
# cv2.imshow('Panda',img)
# key=cv2.waitKey(0)
#- **`key == ord('s')`**:
    #- Checks if the key pressed is the letter `'s'`.
# The function **`ord()`** converts the character `'s'` into its ASCII value.

#1-usul saqlashni
# if key==ord('s'):
#     cv2.imwrite("Panda.png", img)
# cv2.destroyAllWindows()

#2-usul
# filename = 'Panda.png'
# cv2.imwrite(filename, img)
# print('Image saved successfully')

#-----------------------------------------------------------------------------------------------#

#3-qadam imshow() matplotlib bilan

# import numpy as np
#
# import cv2
#
# import matplotlib.pyplot as plt
# img = cv2.imread('panda.jpg', 0)
#
# plt.imshow(img)
# plt.show()
# print(type(img))
# print(img.shape)

#-----------------------------------------------------------------------------------------------#

#4-qadam  Accessing Image properties ( rasmlarni tushunish )

# import numpy as np
#
# import cv2
# #
# img = cv2.imread('panda.jpg', 1)
# print(type(img))
# print(img.shape)
# print(img.size)
# print(img.dtype)
# p = img[1000, 1000]
# print(p)
# # # #img[50, 50] = [0, 255, 0]  # Change one pixel to green (BGR: 0,255,0).
# # #
# # #
# for i in range(500):
#     for j in range(500):
#         p = img[i, j]
#         img[i, j] = [0,0,0]
# # #
# # #
# cv2.imshow('Modified Image', img)
# cv2.waitKey(0)  # Wait for any key press
# cv2.destroyAllWindows()
# cv2.imwrite('modified_panda.jpg', img)  # Save the image

#-----------------------------------------------------------------------------------------------#
# import cv2
#
# img = cv2.imread("panda.jpg", 1)  # Read the image in color (BGR format)
# b, g, r = cv2.split(img)  # Split image into blue, green, and red channels
#
# img[:, :, 0] = 0  # Directly modify the blue channel
#
# #b[:, :] = 0  # Modify the extracted blue channel
#
#
# modified_img = cv2.merge((b, g, r))  # Merge the modified blue, green, and red planes
# cv2.imshow('Modified Image', img)
# cv2.waitKey(0)  # Wait for any key press
# cv2.destroyAllWindows()
# cv2.imwrite('modified_panda.jpg', img)
#-----------------------------------------------------------------------------------------------#
# import cv2
#
# # Load the image (in BGR format)
# img = cv2.imread("Panda.jpg", 1)
#
# # Split the channels
# b, g, r = cv2.split(img)
#
# # Manipulate channels
# #b[:, :] = 0  # Set the blue channel to 0 (removing blue from the image)
# img[:, :, 0]=0
# # # Merge the channels back
# merged_img = cv2.merge((b, g, r))
# #
# # # Show the original and modified images
# cv2.imshow("Original", img)
# cv2.imshow("Modified", merged_img)
#
# # Wait for key press and close the windows
# cv2.waitKey(0)
# cv2.destroyAllWindows()



#-----------------------------------------------------------------------------------------------#

#5-qadam Changing color-space

# import cv2
# image_path = r'panda.jpg'
# img = cv2.imread(image_path)
#
# gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
#
# cv2.imshow('Original', img)
# cv2.imshow('Gray', gray)
#
# cv2.waitKey(0)
# cv2.destroyAllWindows()

#-----------------------------------------------------------------------------------------------#
# # OpenCV kutubxonasini import qilish
# import cv2
#
# # Rasm joylashuvi (file manzili) ko'rsatiladi
# image_path = r'panda.jpg'
#
# # Rasmni yuklash (rangi bilan, BGR formatda)
# img = cv2.imread(image_path)
#
# # Rasmni BGR formatdan kulrang formatga (grayscale) o'tkazish
# gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
#
# # Asl (rangli) rasmni ko'rsatish
# cv2.imshow('Original', img)
#
# # Kulrang (grayscale) rasmni ko'rsatish
# cv2.imshow('Gray', gray)
#
# # Istalgan klaviatura tugmasi bosilguncha dasturni kutish
# cv2.waitKey(0)
#
# # Barcha oynalarni yopish
# cv2.destroyAllWindows()


#-----------------------------------------------------------------------------------------------#

#6-qadam Resizing the image (rasmni o'zgartirish o'lchamini)

# import numpy as np
#
# import cv2
#
# image_path = r'panda.jpg'
# img = cv2.imread(image_path)
#
#
# resized_img = cv2.resize(img, (500, 500))
# cv2.imshow('Original', img)
# cv2.imshow('Resized', resized_img)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

#-----------------------------------------------------------------------------------------------#

#7-qadam Displaying text(rasmga text yozish)

# import cv2
#
# image_path = r'panda.jpg'
# img = cv2.imread(image_path)
# #text = 'OpenCV'
# cordinates = (350, 350)
# font = cv2.FONT_HERSHEY_SIMPLEX
# font_scale = 5
# color = (0, 250, 0)
# thickness = 5
#
# cv2.putText(img, 'OpenCV', cordinates, font, font_scale, color, thickness)
# #cv2.putText(img, 'OpenCV', (100, 100), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
# print(img.shape)
# cv2.imshow('Image', img)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

#-----------------------------------------------------------------------------------------------#

#8-qadam Opencv-Python Bitwise Operations

# import cv2 as cv
# import numpy as np
#
# img1 = cv.imread('Lenna.png')
# img2 = cv.imread('opencv.png')
# rows, cols, channels = img2.shape
# roi = img1[0:rows, 0:cols]
# img2gray = cv.cvtColor(img2, cv.COLOR_BGR2GRAY)
# ret, mask = cv.threshold(img2gray, 10, 255, cv.THRESH_BINARY)
# mask_inv = cv.bitwise_not(mask)
#
# img1_bg = cv.bitwise_and(roi, roi, mask=mask_inv)
#
# img2_fg = cv.bitwise_and(img2, img2, mask=mask)
#
# dst = cv.add(img1_bg, img2_fg)
# img1[0:rows, 0:cols] = dst
#
# cv.imshow('Result', img1)
# cv.waitKey(0)
# cv.destroyAllWindows()

#-----------------------------------------------------------------------------------------------#

#9-qadam Draw shapes and text
#
# import cv2
#
# import numpy as np
#
# img = cv2.imread('Lenna.png', 1)
# cv2.line(img, (20, 400), (400,20), (255,255,255), 3)
# cv2.rectangle(img, (200, 100), (400, 400), (0,255,0), 5)
# cv2.circle(img, (80, 80), 55, (255,255,0), -1)
# cv2.ellipse(img, (300, 450), (100, 20), 5, 0, 360, ( 0,0,255), -1)
#
# cv2.imshow("Image", img)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

#-----------------------------------------------------------------------------------------------#

#10-qadam cv2.putText()


# import numpy as pd
#
# import cv2
# img = cv2.imread('Lenna.png', 1)
# txt = "Bu Lenna opa"
#
# font = cv2.FONT_HERSHEY_SIMPLEX
#
# cv2.putText(img, txt, (10, 100), font, 2, (0, 255, 255), 2, cv2.LINE_AA)
#
# cv2.imshow("Lenna", img)
#
# cv2.waitKey(0)
# cv2.destroyAllWindows()


#-----------------------------------------------------------------------------------------------#

#11-qadam Handling mouse events

# import numpy as np
# import cv2
#
# def drawfunction(event, x,y, flags, param):
#     if event == cv2.EVENT_MBUTTONDBLCLK:
#         cv2.circle(img, (x,y), 12, (255,255,255), -1)
#
# img = cv2.imread('Lenna.png')
# cv2.namedWindow('image')
#
# cv2.setMouseCallback('image', drawfunction)
# while(1):
#     cv2.imshow('image', img)
#     key = cv2.waitKey(1)
#     if key == 27:
#         break
# cv2.destroyAllWindows()


#-----------------------------------------------------------------------------------------------#
#
# import numpy as np
#
# import cv2
#
# drawing = True
#
# shape = 'r'
#
# def draw_circle(event, x, y, flags, param):
#     global x1, x2
#     if event == cv2.EVENT_LBUTTONDOWN:
#         drawing = True
#         x1, x2 = x, y
#     elif event == cv2.EVENT_LBUTTONUP:
#         drawing = False
#         if shape == 'r':
#             cv2.rectangle(img, (x1, x2), (x, y), (0, 255, 0), -1)
#         if shape == 'l':
#             cv2.line(img, (x1, x2), (x, y), (255, 255, 0), 3)
#         if shape == 'c':
#             cv2.circle(img, (x, y), 20, (255,255,0), -1)
# img = cv2.imread('Lenna.png')
# cv2.namedWindow('image')
#
# cv2.setMouseCallback('image', draw_circle)
# while True:
#     cv2.imshow('image', img)
#     key = cv2.waitKey(1)
#     if key == ord('1'):
#         shape = 'r'
#     if key == ord('2'):
#         shape = 'l'
#     if key == ord('3'):
#         shape = 'c'
#
#     if key == 27:
#         break
# cv2.destroyAllWindows()


#-----------------------------------------------------------------------------------------------#

#12-qadam Add tackbar

# import numpy as np
# import cv2 as cv

# img = np.zeros((400,400,3), np.uint8)

# cv.namedWindow('image')

# def nothing(x):
#     pass


# cv.createTrackbar('R','image',0,255,nothing)
# cv.createTrackbar('G','image',0,255,nothing)
# cv.createTrackbar('B','image',0,255,nothing)

# while(1):
#     cv.imshow('image',img)
#     k = cv.waitKey(1) & 0xFF
#     if k == 27:
#         break
#     r = cv.getTrackbarPos('R','image')
#     g = cv.getTrackbarPos('G','image')
#     b = cv.getTrackbarPos('B','image')

#     cv.rectangle(img,(100,100),(200,200),(b,g,r),-1)
# cv.destroyAllWindows()

#-----------------------------------------------------------------------------------------------#

#13-qadam resize and rotate an image

# import numpy as np
# import cv2

# img = cv2.imread('Lenna.png', 1)
# height, width = img.shape[:2]

# res = cv2.resize(img, (int(width/2), int(height/2)), interpolation=cv2.INTER_AREA)

# cv2.imshow('Original', img)
# cv2.imshow('Resized', res)
# #cv2.imwrite('resized.jpg', res)
# cv2.waitKey(
#     0
# )

# cv2.destroyAllWindows()
#-----------------------------------------------------------------------------------------------#
# import numpy as np
# import cv2
#
# img = cv2.imread('Lenna.png', 1)
# height, width = img.shape[:2]
#
# center = (width//2, height//2)
# mat = cv2.getRotationMatrix2D(center, 90 , 1)
# #rotimg = cv2.warpAffine(img, mat, (width, height))
# rotimg = cv2.warpPerspective(img, mat, (width, height))
# cv2.imshow('Original', img)
# cv2.imshow('Rotated', rotimg)
#
# cv2.waitKey(0)
# cv2.destroyAllWindows()

# import cv2
# import numpy as np
#
# # Example matrix (replace with the actual matrix 'mat' in your code)
# mat = np.array([
#     [1, 0, 100],
#     [0, 1, 50],
#     [0, 0, 1]
# ])  # This should be your transformation matrix
#
# # Ensure the matrix is 3x3
# if mat.shape != (3, 3):
#     raise ValueError("Transformation matrix 'mat' must be 3x3.")
#
# # Convert to float32
# mat = np.asarray(mat, dtype=np.float32)
#
# # Image and dimensions for warpPerspective (examples; replace with actual values)
# img = cv2.imread("Lenna.png")  # Load your image
# height, width = img.shape[:2]  # Get the image dimensions
#
# # Now pass the matrix and parameters correctly
# rotimg = cv2.warpPerspective(img, mat, (width, height))
#
# cv2.imshow('Original', img)
# cv2.imshow('Rotated', rotimg)
#
# cv2.waitKey(0)
# cv2.destroyAllWindows()


#-----------------------------------------------------------------------------------------------#
#14-qadam Image Threshold


# import cv2 as cv

# import numpy as np

# from matplotlib import pyplot as plt

# img = cv.imread('gradient.png', 0 )

# ret, img1 = cv.threshold(img, 127, 255, cv.THRESH_BINARY)

# plt.subplot(2,3,1),plt.imshow(img, 'gray', vmin=0, vmax=255)
# plt.title("original")

# plt.subplot(2,3,2),plt.imshow(img1, 'gray', vmin=0, vmax=0)

# plt.title('Binary')
# plt.show()

#-----------------------------------------------------------------------------------------------#
# import cv2 as cv
# import numpy as np

# from matplotlib import pyplot as plt

# img = cv.imread('Lenna.png', 0)

# img =  cv.medianBlur(img, 5)

# th1  = cv.adaptiveThreshold(img, 255, cv.ADAPTIVE_THRESH_MEAN_C, \
#                             cv.THRESH_BINARY, 11, 2)

# th2 = cv.adaptiveThreshold(img, 255, cv.ADAPTIVE_THRESH_GAUSSIAN_C, \
#                            cv.THRESH_BINARY, 11, 2)

# titles = ["original", 'mean thresholding', 'gaussian thresholding']
# images = [img, th1, th2]

# for i in range(3):
#     plt.subplot(2,2, i+1), plt.imshow(images[i], 'gray')
#     plt.title(titles[i])
#     plt.xticks([]),plt.yticks([])
# plt.show()

#-----------------------------------------------------------------------------------------------#

# import cv2 as cv

# import numpy as np

# from matplotlib import pyplot as plt

# img = cv.imread("Lenna.png", 0)

# ret1, img1 = cv.threshold(img, 127, 255, cv.THRESH_BINARY)

# ret2, img2 = cv.threshold(img, 0, 255, cv.THRESH_BINARY+cv.THRESH_OTSU)
# plt.subplot(2,2,1),plt.imshow(img, 'gray', vmin=0, vmax=255)
# plt.title('Original')

# plt.subplot(2,2,2),plt.imshow(img1, 'gray')

# plt.title('Binary')

# plt.subplot(2,2,3),plt.imshow(img2, 'gray')

# plt.title('OTSU')
# plt.show()

#-----------------------------------------------------------------------------------------------#
#15-qadam Image filtering

# import numpy as np

# import cv2 as cv

# from matplotlib import pyplot as plt

# img =  cv.imread('opencv.png')
# kernel = np.ones((3,3),np.float32)/9 
# dst = cv.filter2D(img,-1,kernel) 
# plt.subplot(121),plt.imshow(img),plt.title('Original') 
# plt.xticks([]), plt.yticks([]) 
# plt.subplot(122),plt.imshow(dst),plt.title('Convolved') 
# plt.xticks([]), plt.yticks([]) 
# plt.show() 

#-----------------------------------------------------------------------------------------------#
#New lesson
#16-qadam Display images in multiple modes
# import cv2

# # Read an image in color mode
# img_color = cv2.imread('lenna.png', 1)  # 1 = color

# # Read an image in grayscale mode
# img_gray = cv2.imread('lenna.png', 0)  # 0 = grayscale

# # Show both images
# cv2.imshow('Color Image', img_color)
# cv2.imshow('Gray Image', img_gray)

# cv2.waitKey(0)  # Wait for any key press
# cv2.destroyAllWindows()  # Close all windows


#-----------------------------------------------------------------------------------------------#
#17-qadam playing Webcam Video
# import cv2

# cap = cv2.VideoCapture(0)  # 0 means default camera

# while True:
#     ret, frame = cap.read()  # Read one frame
#     if not ret:
#         break
#     cv2.imshow('Webcam', frame)  # Show the frame

#     if cv2.waitKey(1) & 0xFF == ord('q'):  # Press 'q' to quit
#         break

# cap.release()  # Release the camera
# cv2.destroyAllWindows()

#-----------------------------------------------------------------------------------------------#
#18-qadam Capture Videos using Opencv
# import cv2

# cap = cv2.VideoCapture(0)  # Open camera

# # Define codec and create VideoWriter object
# fourcc = cv2.VideoWriter_fourcc(*'XVID')
# out = cv2.VideoWriter('output.avi', fourcc, 20.0, (640,480))

# while True:
#     ret, frame = cap.read()
#     if not ret:
#         break
#     out.write(frame)  # Save frame into output file
#     cv2.imshow('Recording...', frame)

#     if cv2.waitKey(1) & 0xFF == ord('q'):
#         break

# cap.release()
# out.release()
# cv2.destroyAllWindows()

#-----------------------------------------------------------------------------------------------#
#19-qadam Playing Video from File
# import cv2

# cap = cv2.VideoCapture('output.avi')  # Load a video file

# while cap.isOpened():
#     ret, frame = cap.read()
#     if not ret:
#         break
#     cv2.imshow('Video File', frame)

#     if cv2.waitKey(25) & 0xFF == ord('q'):
#         break

# cap.release()
# cv2.destroyAllWindows()

#-----------------------------------------------------------------------------------------------#
#20-qadam Basic Operations on images using Opencv
# import cv2

# img = cv2.imread('Lenna.png')

# # Resize the image
# img_resized = cv2.resize(img, (300, 300))

# # Rotate the image 90 degrees
# img_rotated = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)

# cv2.imshow('Original', img)
# cv2.imshow('Resized', img_resized)
# cv2.imshow('Rotated', img_rotated)

# cv2.waitKey(0)
# cv2.destroyAllWindows()

#-----------------------------------------------------------------------------------------------#
#21-qadam Access Pixel values and Modify Them
# import cv2

# img = cv2.imread('panda.jpg')

# # Access pixel at (100, 100)
# pixel = img[1000, 1000]
# print('Original Pixel Value:', pixel)

# # Modify pixel (change to Red)
# img[100, 100] = [255, 0, 0]

# cv2.imshow('Modified Image', img)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

#-----------------------------------------------------------------------------------------------#
#22-qadam Access Image Properties 
# import cv2

# img = cv2.imread('Lenna.png')

# print('Shape (height, width, channels):', img.shape)
# print('Size (total pixels):', img.size)
# print('Data type:', img.dtype)

#---q Setting region of image
# import cv2

# img = cv2.imread('panda.jpg')

# # Crop a part of the image (ROI - Region Of Interest)
# roi = img[100:300, 200:500]

# cv2.imshow('Region', roi)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

#-----------------------------------------------------------------------------------------------#
#24-qadam Splitting and Merging Images
# import cv2

# img = cv2.imread('Lenna.png')

# # Split the image into Blue, Green, Red channels
# b, g, r = cv2.split(img)

# # Merge them back
# merged = cv2.merge((b, g, r))

# cv2.imshow('Blue Channel', b)
# cv2.imshow('Green Channel', g)
# cv2.imshow('Red Channel', r)
# cv2.imshow('Merged Image', merged)

# cv2.waitKey(0)
# cv2.destroyAllWindows()
#-----------------------------------------------------------------------------------------------#
#25-qadam change the image color

# import cv2
# img_file = 'Lenna.png'

# img = cv2.imread(img_file)

# color_change = cv2.cvtColor(img, cv2.COLOR_RGB2LAB)


# cv2.imshow('changed image', img)
# cv2.waitKey(0)  
# cv2.destroyAllWindows()
