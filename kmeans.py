'''
AI USE DECLARATION
'''

import os
import re

def build_bow(path):
    tf_bow=[]
    doc_list=[]
    freq_total_hash={}
    word_amount=0
    #checks if dataset has 'tech' folder
    for filename in os.listdir(path):
        freq_doc_hash={}
        f=open(path+"/"+filename)
        for line in f:
            line_arr=line.strip().split(' ')
            if line_arr[0]=='':
                continue
            # print(line_arr)
            i=0
            while i<len(line_arr):
                line_arr[i]=re.sub(r"[^a-zA-Z0-9]+",'',line_arr[i]).lower()
                if line_arr[i]=='':
                    line_arr.pop()
                    i+=1
                i+=1
            # print(line_arr)
            for word in line_arr:
                if word not in freq_total_hash:
                    word_amount+=1
                if word in freq_doc_hash:
                    freq_doc_hash[word]+=1
                    freq_total_hash[word]+=1
                elif word in freq_total_hash:
                    freq_doc_hash[word]=1
                    freq_total_hash[word]+=1
                else:
                    freq_doc_hash[word]=1
                    freq_total_hash[word]=1
        
        print(filename,freq_doc_hash)
        doc_list.append(freq_doc_hash)

        for word in freq_doc_hash:
            num=0
            for key in freq_doc_hash:
                num+=freq_doc_hash[key]
            
            print(word,str(freq_doc_hash[word]/num))

        f.close()

print("please input the absolute path of the folder containing the text files to process")
path=input("absolute path to dataset:")
build_bow(path)