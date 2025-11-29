import zlib,base64

def compress(input_file,output_file):
    data=open(input_file, 'r').read()
    data_bytes= bytes(data,'utf-8')

    compressed_data=zlib.compress(data_bytes,9)
    compressed = base64.b64encode(compressed_data)
    decoded_data=compressed.decode('utf-8')
    compressed_file = open(output_file,'w')
    compressed_file.write(str(decoded_data))


def decompress(input_file,output_file):
    file_content= open(input_file, 'r').read()
    file_content.encode('utf-8')
    decompressed_data= zlib.decompress(base64.b64decode(file_content))
    decoded_data= decompressed_data.decode('utf-8') 
    file= open(output_file,'w')
    file.write(str(decoded_data))
    file.close()

