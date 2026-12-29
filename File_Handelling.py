"""
File Handelling :
    Python can be used to perform operations on a file.
    File handling in Python allows us to create, read, write, append, and delete files using Python programs.
    It is useful when we want to store data permanently instead of storing it temporarily in variables.(We store programm in files)

    Types of files :
        Text Files :
            .txt, .csv, .py
 
        Binary Files :
            .jpg, .png, .pdf, .mp3

1] Opening a file :
     we have to open a file before reading or writing.
        syntax:
            f = open("file_name", "mode")
                Where,
                file_name = file name & Path
                mode = read_mode(r) or write_mode(w) 

2] Closing a File :
    syntax :
        f.close() 

3] Writing to a File :
     The write() method writes a string to a text file. 

    Using with statement :
     Python provides the with statement to handle files automatically.
     It automatically closes the file when the block finishes, even if an exception occurs. 

4] Appending data into a file :
       The append (a) mode adds new content at the end without deleting existing content.

5] Deleting a File :
     To delete a file, Python provides the os module.

"""

# Opening a file :
# file = open("demo.txt", "r")
# data = file.read() -----> For reading entire file
# data = file.readline() -----> Reads one line at time (line1 = file.readline())
# print(data)
# print(type(data))
# file.close()  -----> Closing the file



# Closing using with statement: 
# with open("student.txt", "r") as file:
# data = file.read()
# print(data)



# Writing to File :
# f = open("demo.txt", "w")
# f.write("The dta is overridden.")



# Appending data into a file :
# f = open("demo.txt", "w")
# f.write("I am now moving forward to learn data analytics")



# Deleting a File :
# import os
# os.remove("File_name")