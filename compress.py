import zlib,base64

data=open('demo.txt', 'r').read()
data_bytes= bytes(data,'utf-8')

compressed_data=zlib.compress(data_bytes,9)
compressed = base64.b64encode(compressed_data)
decoded_data=compressed.decode('utf-8')
compressed_file = open('compressed.txt','w')
compressed_file.write(str(decoded_data))

decompress_data=zlib.decompress(base64.b64decode(compressed))
print(decompress_data)

