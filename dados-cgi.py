#!/usr/bin/env python3
import os
import sys
from urllib.parse import unquote

qString = unquote(os.getenv("QUERY_STRING"))
dados = unquote(sys.stdin.read())

print("Content-type: text/html;charset=utf-8\r\n\r");
print("<html><head><title>Resposta</title></head>\r");
print("<body><h1>Dados Recebidos</h1>\r");
print("<h1>Query: {}</h1>\r".format(qString));
print("<h1>Dados: {}</h1>\r".format(dados));
print("</body></html>\r");

