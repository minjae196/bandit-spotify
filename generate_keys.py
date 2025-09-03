#!/usr/bin/env python3
"""
보안 키 생성 스크립트
실행: python generate_keys.py
"""

import secrets
import string

def generate_secure_key(length=32):
    """안전한 랜덤 키 생성"""
    return secrets.token_urlsafe(length)

def generate_password(length=16):
    """복잡한 패스워드 생성"""
    alphabet = string.ascii_letters + string.digits + "!@#$%^&*"
    return ''.join(secrets.choice(alphabet) for _ in range(length))

def main():
    print("🔐 Music Recommender 보안 키 생성기")
    print("=" * 50)
    
    # 필수 보안 키들
    secret_key = generate_secure_key(32)
    jwt_secret = generate_secure_key(32)
    
    print("\n📋 Render 환경변수에 복사해서 붙여넣으세요:")
    print("-" * 50)
    print(f"SECRET_KEY={secret_key}")
    print(f"JWT_SECRET={jwt_secret}")
    print("ENVIRONMENT=production")
    
    print("\n🔑 추가 보안 옵션:")
    print("-" * 50)
    print(f"SESSION_SECRET={generate_secure_key(24)}")
    print(f"ENCRYPTION_KEY={generate_secure_key(32)}")
    print(f"ADMIN_PASSWORD={generate_password(16)}")
    
    print("\n✅ 주의사항:")
    print("- 이 키들을 안전한 곳에 백업하세요")
    print("- 절대 공개 저장소에 커밋하지 마세요")
    print("- 프로덕션과 개발 환경은 다른 키를 사용하세요")
    
    # .env 파일도 생성
    with open('.env.production.example', 'w') as f:
        f.write(f"""# Production Environment Variables
# 생성 날짜: {__import__('datetime').datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

# 보안 키들 (각 환경마다 다르게 설정)
SECRET_KEY={secret_key}
JWT_SECRET={jwt_secret}
ENVIRONMENT=production

# Spotify API (실제 값으로 변경 필요)
SPOTIFY_CLIENT_ID=your_spotify_client_id_here
SPOTIFY_CLIENT_SECRET=your_spotify_client_secret_here

# Last.fm API (실제 값으로 변경 필요)
LASTFM_API_KEY=your_lastfm_api_key_here

# Render 설정
RENDER=true
RENDER_EXTERNAL_URL=https://your-app-name.onrender.com
SPOTIPY_REDIRECT_URI=https://your-app-name.onrender.com/callback

# 선택사항 - 데이터베이스
# DATABASE_URL=postgresql://user:password@localhost:5432/musicrecommender

# 선택사항 - 추가 보안
SESSION_SECRET={generate_secure_key(24)}
ENCRYPTION_KEY={generate_secure_key(32)}
""")
    
    print(f"\n📁 .env.production.example 파일이 생성되었습니다!")
    print("   실제 API 키들을 입력한 후 .env로 이름을 변경하세요.")

if __name__ == "__main__":
    main()