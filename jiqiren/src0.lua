-- Version: Lua 5.3.5
-- 此线程为主线程，可调用任何指令

function main()
  qa,qb = receive()
  local Option={SpeedL=50, AccL=20, Start=10, ZLimit=-10, End=10,SYNC=1}
  if qa == 'WIFI' then
    Jump(qb, Option)
    DO(3,1)
    Jump(P2, Option)
    DO(3,0)
    DO(1,1)
    Wait(500)
    DO(1,0)   
    Jump(P1, Option)
    send('paizhao')
  elseif qa == 'GPS' then
    Jump(qb, Option)
    DO(3,1)
    Jump(P3, Option)
    DO(3,0)
    DO(1,1)
    Wait(500)
    DO(1,0)   
    Jump(P1, Option)
    send('paizhao')
  elseif qa == 'Guangmin' then
    Jump(qb, Option)
    DO(3,1)
    Jump(P5, Option)
    DO(3,0)
    DO(1,1)
    Wait(500)
    DO(1,0)   
    Jump(P1, Option)
    send('paizhao')
  elseif qa == 'Wubian' then
    Jump(qb, Option)
    DO(3,1)
    Jump(P7, Option)
    DO(3,0)
    DO(1,1)
    Wait(500)
    DO(1,0)   
    Jump(P1, Option)
    send('paizhao')
  elseif qa == 'Zhongli' then
    Jump(qb, Option)
    DO(3,1)
    Jump(P6, Option)
    DO(3,0)
    DO(1,1)
    Wait(500)
    DO(1,0)   
    Jump(P1, Option)
    send('paizhao')
  elseif qa == 'Dianzi' then
    Jump(qb, Option)
    DO(3,1)
    Jump(P4, Option)
    DO(3,0)
    DO(1,1)
    Wait(500)
    DO(1,0)   
    Jump(P1, Option)
    send('paizhao')
  
  elseif qa == 'X+' then
    local Offset={10, 0, 0, 0}
    RelMovJ(Offset)
  elseif qa == 'X-' then
    local Offset={-10, 0, 0, 0}
    RelMovJ(Offset)
  elseif qa == 'Y+' then
    local Offset={0, 10, 0, 0}
    RelMovJ(Offset)
  elseif qa == 'Y-' then
    local Offset={0, -10, 0, 0}
    RelMovJ(Offset)
  elseif qa == 'Z+' then
    local Offset={0, 0, 10, 0}
    RelMovJ(Offset)
  elseif qa == 'Z-' then
    local Offset={0, 0, -10, 0}
    RelMovJ(Offset)
  elseif qa == 'Home' then
    MovJ(P8)
  end
end

start()
local Option={SpeedL=50, AccL=20, Start=10, ZLimit=-10, End=10,SYNC=1}
Jump(P1, Option)

while true do
  main()
end
















