"""
案例:演示编解码



细节:
    1.编码=把我们看懂的转成我们看不懂的.
         '字符串'.encode(码表)
    2.解码=把我们看不懂的转成 我们看懂的.
          二进制.decode(码表)
    3.只要乱码了，原因只有一个，编解码不同.
    4.英文字母，数字，特殊符号无论什么码都只占1个字节，中文在gbk 占2个字节，utf-8占3个字节.
    5.二进制数据特殊写法,即:b'字母 数字 特殊符号'，该方式针对于中文无效.


"""

    #需求1:编码.
s1='蜜雪冰城tmm123'
print(s1.encode())       #b'\xe8\x9c\x9c\xe9\x9b\xaa\xe5\x86\xb0\xe5\x9f\x8etmm123'                        
print(s1.encode('utf-8'))#b'\xe8\x9c\x9c\xe9\x9b\xaa\xe5\x86\xb0\xe5\x9f\x8etmm123'
print(s1.encode('gbk'))  # #b'\xc3\xdb\xd1\xa9\xb1\xf9\xb3\xc7tmm123'
print('-'*23)

#需求2:解码

bys=b'\xe8\x9c\x9c\xe9\x9b\xaa\xe5\x86\xb0\xe5\x9f\x8etmm123'
print(type(bys))  #<class 'bytes'>


s2=bys.decode()
s3=bys.decode('utf-8')
print(s2)     #蜜雪冰城tmm123
print(s3)     #蜜雪冰城tmm123
print('-'*23)

s4=bys.decode('gbk')
print(s4)    #铚滈洩鍐板煄tmm123

