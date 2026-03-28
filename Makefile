all: server

clean:
	@rm -rf *.o
	@rm -rf server

server: main.o httpd.o
	gcc -o server $^ -fno-stack-protector -g -z execstack

main.o: main.c httpd.h
	gcc -c -o main.o main.c -fno-stack-protector -g

httpd.o: httpd.c httpd.h
	gcc -c -o httpd.o httpd.c -fno-stack-protector -g
