from http.server import HTTPServer, BaseHTTPRequestHandler
import json

# قاعدة بيانات تجريبية للحسابات الصحيحة
database = {
    "player1@gmail.com": "pass123",
    "gamer_pro@yahoo.com": "secret456",
    "test@example.com": "secret123"
}

class SimpleHandler(BaseHTTPRequestHandler):
    def do_POST(self):
        if self.path == '/api/login':
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            
            try:
                data = json.loads(post_data.decode('utf-8'))
                username = data.get("username")
                password = data.get("password")
                
                # التحقق من صحة الحساب
                if username in database and database[username] == password:
                    response = {"status": "success", "message": "Login successful!"}
                    self.send_response(200)
                else:
                    response = {"status": "failed", "message": "Invalid credentials"}
                    self.send_response(401)
                    
                self.send_header('Content-Type', 'application/json')
                self.end_headers()
                self.wfile.write(json.dumps(response).encode('utf-8'))
                
            except Exception as e:
                self.send_response(400)
                self.end_headers()
        else:
            self.send_response(404)
            self.end_headers()

if __name__ == '__main__':
    server_address = ('127.0.0.1', 5000)
    httpd = HTTPServer(server_address, SimpleHandler)
    print("[+] السيرفر المحلي يعمل الآن على http://127.0.0.1:5000 (بدون فلاسك)")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
