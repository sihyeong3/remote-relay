import socket
import threading
import os

# Koyeb에서 부여하는 포트를 사용합니다 (기본값 8080)
PORT = int(os.environ.get("PORT", 8080))

def handle_relay(client_conn, host_conn):
    def forward(src, dst):
        try:
            while True:
                data = src.recv(1024 * 64)
                if not data: break
                dst.sendall(data)
        except: pass
        finally:
            try: src.close(); dst.close()
            except: pass

    threading.Thread(target=forward, args=(client_conn, host_conn), daemon=True).start()
    forward(host_conn, client_conn)

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(('0.0.0.0', PORT))
server.listen(5)
print(f"🚀 중계 서버가 포트 {PORT}에서 가동 중입니다.")

while True:
    try:
        print("📍 데스크탑(Host) 연결 대기 중...")
        host_conn, addr1 = server.accept()
        print(f"✅ 데스크탑 연결됨: {addr1}")
        
        print("📍 노트북(Client) 연결 대기 중...")
        client_conn, addr2 = server.accept()
        print(f"✅ 노트북 연결됨: {addr2}")
        
        threading.Thread(target=handle_relay, args=(client_conn, host_conn), daemon=True).start()
    except Exception as e:
        print(f"❌ 에러 발생: {e}")