from flask import Flask, render_template_string

app = Flask(__name__)

# ── 프로필 정보 ──────────────────────────────────────────
profile = {
    'name': '최경희',
    'degree': '행정학박사',
    'role': '정책지원관',
    'org': '달서구의회',
    'bio': '달서구의회 정책지원팀에서 의원들의 의정활동을 지원하며 더 나은 지역사회를 만들어갑니다. 데이터 분석과 파이썬 프로그래밍을 활용한 업무 효율화에 관심이 많습니다.',
    'email': 'kh0320@korea.kr',
    'phone': '053-667-5310',
    'skills': [
        {'icon': '📋', 'name': '의정활동 지원', 'desc': '조례 검토, 서면질문, 5분자유발언, 구정질문 등 의정활동 전반 지원'},
        {'icon': '🔍', 'name': '정책 조사·분석', 'desc': '의정활동참고자료 조사 및 타 지자체 사례 비교 분석'},
        {'icon': '🎓', 'name': '행정학 전문지식', 'desc': '행정학박사 취득, 지방자치·조례·의회 운영 전문 지식 보유'},
        {'icon': '🐍', 'name': 'Python 프로그래밍', 'desc': '웹 크롤링, 데이터 분석, 업무 자동화'},
        {'icon': '📊', 'name': '데이터 분석', 'desc': 'Excel·openpyxl 활용 성과 집계 및 보고서 작성'},
        {'icon': '🤝', 'name': '소통·협력', 'desc': '의원, 집행부, 연구기관 등 다양한 이해관계자와의 협력'},
    ]
}

# ── HTML 템플릿 ──────────────────────────────────────────
HTML = '''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{{ p.name }} | {{ p.role }}</title>
<style>
* { margin:0; padding:0; box-sizing:border-box; }
:root { --primary:#667eea; --secondary:#764ba2; --dark:#2d3748; --gray:#718096; --light:#f7fafc; }
html { scroll-behavior:smooth; }
body { font-family:"Malgun Gothic","Apple SD Gothic Neo",sans-serif; color:var(--dark); }

nav {
  position:fixed; top:0; width:100%; z-index:100;
  background:rgba(255,255,255,0.95); backdrop-filter:blur(8px);
  box-shadow:0 1px 12px rgba(0,0,0,0.08);
  display:flex; justify-content:space-between; align-items:center;
  padding:0 60px; height:64px;
}
.logo { font-size:1.1rem; font-weight:700; color:var(--primary); }
.nav-links { display:flex; gap:28px; list-style:none; }
.nav-links a { text-decoration:none; color:var(--gray); font-weight:500; transition:color .2s; }
.nav-links a:hover { color:var(--primary); }

#hero {
  min-height:100vh;
  background:linear-gradient(135deg,#667eea 0%,#764ba2 100%);
  display:flex; flex-direction:column;
  justify-content:center; align-items:center;
  text-align:center; padding:100px 20px 60px;
}
.avatar {
  width:130px; height:130px; border-radius:50%;
  background:rgba(255,255,255,.2); border:4px solid rgba(255,255,255,.6);
  display:flex; align-items:center; justify-content:center;
  font-size:4rem; margin-bottom:24px;
}
.hero-name { font-size:3rem; font-weight:800; color:white; margin-bottom:10px; }
.hero-role { font-size:1.15rem; color:rgba(255,255,255,.85); margin-bottom:8px; }
.hero-degree {
  display:inline-block; background:rgba(255,255,255,.2);
  color:white; padding:5px 16px; border-radius:20px;
  font-size:.9rem; margin-bottom:20px; border:1px solid rgba(255,255,255,.4);
}
.hero-desc { font-size:1rem; color:rgba(255,255,255,.75); max-width:480px; line-height:1.8; }
.hero-btns { display:flex; gap:14px; margin-top:32px; }
.btn {
  padding:12px 28px; border-radius:30px; font-size:.95rem;
  font-weight:600; text-decoration:none; border:none; cursor:pointer;
  transition:transform .2s, box-shadow .2s;
}
.btn:hover { transform:translateY(-2px); box-shadow:0 8px 20px rgba(0,0,0,.2); }
.btn-white { background:white; color:var(--primary); }
.btn-outline { background:transparent; color:white; border:2px solid rgba(255,255,255,.7); }

section { padding:90px 20px; }
.container { max-width:860px; margin:0 auto; }
.section-title { font-size:2rem; font-weight:800; text-align:center; margin-bottom:10px; }
.section-sub { text-align:center; color:var(--gray); margin-bottom:48px; }
.divider {
  width:50px; height:4px; border-radius:2px;
  background:linear-gradient(90deg,var(--primary),var(--secondary));
  margin:12px auto 44px;
}

#about { background:var(--light); }
.about-grid { display:grid; grid-template-columns:1fr 1fr; gap:40px; align-items:center; }
.about-img {
  background:linear-gradient(135deg,var(--primary),var(--secondary));
  border-radius:20px; height:260px;
  display:flex; align-items:center; justify-content:center; font-size:5rem;
}
.about-text h3 { font-size:1.3rem; margin-bottom:14px; }
.about-text p { color:var(--gray); line-height:1.9; margin-bottom:12px; font-size:.97rem; }
.tags { display:flex; flex-wrap:wrap; gap:8px; margin-top:16px; }
.tag {
  background:white; border:1px solid #e2e8f0;
  padding:6px 14px; border-radius:20px;
  font-size:.85rem; color:var(--primary); font-weight:600;
}

#skills { background:white; }
.skills-grid { display:grid; grid-template-columns:repeat(3,1fr); gap:20px; }
.skill-card {
  background:var(--light); border-radius:16px; padding:26px 20px;
  text-align:center; border:1px solid #e2e8f0;
  transition:transform .2s, box-shadow .2s;
}
.skill-card:hover { transform:translateY(-4px); box-shadow:0 12px 30px rgba(0,0,0,.08); }
.skill-icon { font-size:2.2rem; margin-bottom:12px; }
.skill-name { font-size:.95rem; font-weight:700; margin-bottom:8px; }
.skill-desc { font-size:.85rem; color:var(--gray); line-height:1.6; }

#contact {
  background:linear-gradient(135deg,#667eea 0%,#764ba2 100%);
  text-align:center; color:white;
}
#contact .section-title { color:white; }
#contact .section-sub { color:rgba(255,255,255,.8); margin-bottom:0; }
#contact .divider { background:rgba(255,255,255,.4); }
.contact-cards { display:flex; justify-content:center; gap:20px; flex-wrap:wrap; margin-top:36px; }
.contact-card {
  background:rgba(255,255,255,.15); backdrop-filter:blur(8px);
  border:1px solid rgba(255,255,255,.25); border-radius:16px;
  padding:22px 28px; text-decoration:none; color:white;
  transition:background .2s, transform .2s; min-width:150px;
}
.contact-card:hover { background:rgba(255,255,255,.25); transform:translateY(-3px); }
.contact-card .icon { font-size:1.7rem; margin-bottom:8px; }
.contact-card .label { font-size:.78rem; opacity:.8; margin-bottom:4px; }
.contact-card .value { font-size:.92rem; font-weight:600; }

footer {
  background:var(--dark); color:rgba(255,255,255,.5);
  text-align:center; padding:22px; font-size:.87rem;
}

.fade-up { opacity:0; transform:translateY(24px); transition:opacity .6s ease, transform .6s ease; }
.fade-up.visible { opacity:1; transform:translateY(0); }

@media(max-width:640px){
  nav { padding:0 20px; }
  .hero-name { font-size:2.1rem; }
  .about-grid { grid-template-columns:1fr; }
  .about-img { display:none; }
  .skills-grid { grid-template-columns:1fr 1fr; }
}
</style>
</head>
<body>

<nav>
  <div class="logo">{{ p.name }}</div>
  <ul class="nav-links">
    <li><a href="#hero">홈</a></li>
    <li><a href="#about">소개</a></li>
    <li><a href="#skills">역량</a></li>
    <li><a href="#contact">연락처</a></li>
  </ul>
</nav>

<section id="hero">
  <div class="avatar">👩‍💼</div>
  <h1 class="hero-name">{{ p.name }}</h1>
  <p class="hero-role">{{ p.org }} {{ p.role }}</p>
  <span class="hero-degree">{{ p.degree }}</span>
  <p class="hero-desc">{{ p.bio }}</p>
  <div class="hero-btns">
    <a href="#about" class="btn btn-white">더 알아보기</a>
    <a href="#contact" class="btn btn-outline">연락하기</a>
  </div>
</section>

<section id="about">
  <div class="container fade-up">
    <h2 class="section-title">About Me</h2>
    <div class="divider"></div>
    <div class="about-grid">
      <div class="about-img">🏛️</div>
      <div class="about-text">
        <h3>안녕하세요, {{ p.name }} {{ p.role }}입니다.</h3>
        <p>{{ p.org }}에서 의원들의 의정활동을 지원하며 지역사회 발전에 기여하고 있습니다.</p>
        <p>행정학 이론과 현장 경험을 바탕으로 실질적이고 효과적인 정책 지원을 제공합니다.</p>
        <div class="tags">
          <span class="tag">행정학박사</span>
          <span class="tag">정책지원</span>
          <span class="tag">조례검토</span>
          <span class="tag">데이터분석</span>
          <span class="tag">Python</span>
          <span class="tag">지방의회</span>
        </div>
      </div>
    </div>
  </div>
</section>

<section id="skills">
  <div class="container fade-up">
    <h2 class="section-title">Skills</h2>
    <p class="section-sub">주요 역량과 관심 분야</p>
    <div class="divider"></div>
    <div class="skills-grid">
      {% for s in p.skills %}
      <div class="skill-card">
        <div class="skill-icon">{{ s.icon }}</div>
        <div class="skill-name">{{ s.name }}</div>
        <div class="skill-desc">{{ s.desc }}</div>
      </div>
      {% endfor %}
    </div>
  </div>
</section>

<section id="contact">
  <div class="container fade-up">
    <h2 class="section-title">Contact</h2>
    <p class="section-sub">언제든지 연락주세요</p>
    <div class="divider"></div>
    <div class="contact-cards">
      <a class="contact-card" href="mailto:{{ p.email }}">
        <div class="icon">📧</div>
        <div class="label">이메일</div>
        <div class="value">{{ p.email }}</div>
      </a>
      <a class="contact-card" href="tel:{{ p.phone }}">
        <div class="icon">📞</div>
        <div class="label">전화</div>
        <div class="value">{{ p.phone }}</div>
      </a>
      <a class="contact-card" href="#">
        <div class="icon">🏢</div>
        <div class="label">소속</div>
        <div class="value">{{ p.org }}</div>
      </a>
    </div>
  </div>
</section>

<footer>
  <p>© 2026 {{ p.name }}. All rights reserved.</p>
</footer>

<script>
const ob = new IntersectionObserver(entries => {
  entries.forEach(e => { if(e.isIntersecting) e.target.classList.add('visible'); });
}, { threshold: 0.15 });
document.querySelectorAll('.fade-up').forEach(el => ob.observe(el));
</script>
</body>
</html>'''


@app.route('/')
def index():
    return render_template_string(HTML, p=profile)


if __name__ == '__main__':
    app.run(debug=True)
