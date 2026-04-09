-- 此文件仅用于定义变量和子函数。

function start()
  Err, Socket = TCPCreate(false, "192.168.1.11", 6001)
  TCPStart(Socket, 0)
end

function send(text)
  TCPWrite(Socket, text, 0)
end

function receive()
  Err, RecBuf = TCPRead(Socket, 0, "string")
  data = RecBuf.buf
  print(data)
  msg = split(data, ',')
  print(msg)
  a_result = msg[1]
  x = msg[2]
  y = msg[3]
  r = msg[4]
  get_pos = {coordinate = {x,y,-158.5,r},Tool = 1,User = 0}
  return a_result,get_pos
end

function split(str, delimiter)
  local result = {}
  string.gsub(str, '[^'..delimiter..']+', function(w)
    table.insert(result, w)
  end)
  return result
end