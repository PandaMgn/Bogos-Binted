from mlforkidsimages import MLforKidsImageProject

# treat this key like a password and keep it secret!
key = "042b6370-4a1f-11f1-9528-ed9639f1eae7674a5e30-8e02-4a49-b272-e87a007e1ba4"

# this will train your model and might take a little while
myproject = MLforKidsImageProject(key)
myproject.train_model()

# CHANGE THIS to the image file you want to recognize
demo = myproject.prediction("my-test-image.jpg")

label = demo["class_name"]
confidence = demo["confidence"]

# CHANGE THIS to do something different with the result
print ("result: '%s' with %d%% confidence" % (label, confidence))