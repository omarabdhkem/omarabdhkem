<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0b0c11,100:016EEA&height=120&section=header" width="100%" alt="">

```
__/\\\\____________/\\\\__/\\\\\\\\\\\\\\\__/\\\_______/\\\_        
 _\/\\\\\\________/\\\\\\_\/////////////\\\_\///\\\___/\\\/__       
  _\/\\\//\\\____/\\\//\\\____________/\\\/____\///\\\\\\/____      
   _\/\\\\///\\\/\\\/_\/\\\__________/\\\/________\//\\\\______     
    _\/\\\__\///\\\/___\/\\\________/\\\/___________\/\\\\______    
     _\/\\\____\///_____\/\\\______/\\\/_____________/\\\\\\_____   
      _\/\\\_____________\/\\\____/\\\/_____________/\\\////\\\___  
       _\/\\\_____________\/\\\__/\\\/_____________/\\\/___\///\\\_ 
        _\///______________\///__\///______________\///_______\///__
```

<img align="right" width="400" src="https://media1.giphy.com/media/13HgwGsXF0aiGY/giphy.gif" alt="coding gif" />
<br/>
<img src="https://readme-typing-svg.demolab.com/?color=016EEA&size=18&width=300&height=30&vCenter=true&lines=Omar+Abd+Al-Hakim;Full+Stack+Developer;AI+Agents" alt="Omar Abd Al-Hakim, Full Stack Developer, AI Agents" />
<ul>
  <li>🚀 Building <code>Barzek</code>, an AArch64 to x86_64 binary translation engine in Rust. <code>v1.0.0</code> tagged, alpha in its own README</li>
  <li>🧱 Also building <code>Maabar</code>, an AArch64 user-mode emulator on top of Barzek. Milestone 8: it loads an ARM64 ELF, maps the address space, and answers write and exit through the syscall boundary</li>
  <li>🔧 My <code>ppoll</code> patch to <code>losfair/kemu</code> is open upstream as <a href="https://github.com/losfair/kemu/pull/12">PR #12</a></li>
  <li>🧠 <code>Kzle</code> is in design, not in code: 57 documents, no app yet</li>
  <li>💬 Ask me about React, Node.js, or wiring AI agents into a real product</li>
  <li>▶️ I explain what I build on YouTube when I get a minute</li>
  <li>📍 Based in Egypt, working remotely with teams anywhere</li>
</ul>

<p>
  <a href="https://m7x.online"><img src="https://img.shields.io/badge/m7x.online-222?style=flat-square&logo=googlechrome&logoColor=white" alt="Website"></a>
  <a href="https://www.linkedin.com/in/omarabdhkem"><img src="https://img.shields.io/badge/LinkedIn-0077B5?style=flat-square" alt="LinkedIn"></a>
  <a href="https://devpost.com/omarabdhkem"><img src="https://img.shields.io/badge/Devpost-003E54?style=flat-square&logo=devpost&logoColor=white" alt="Devpost"></a>
</p>

<br clear="right"/>

<img src="https://capsule-render.vercel.app/api?type=rect&color=0:0b0c11,50:016EEA,100:0b0c11&height=2" width="100%" alt="">

## 🔥 Featured Projects

<table>
  <tr>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/omarabdhkem/Barzek">⚙️ Barzek</a></h3>
      <p>AArch64 to x86_64 binary translation engine: a subset of ARM64 lowered to x86_64 and run, checked against a reference interpreter and against <code>qemu-aarch64</code></p>
      <p><code>Rust</code> <code>AArch64</code> <code>x86_64</code> <code>v1.0.0</code> <code>alpha</code></p>
    </td>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/omarabdhkem/Maabar">🧱 Maabar</a></h3>
      <p>AArch64 user-mode emulator on top of Barzek: guest ELF loader, address space, execution loop, guest state at every boundary. Milestone 8: the static musl image now reaches __libc_start_main</p>
      <p><code>Rust</code> <code>Emulator</code></p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/omarabdhkem/CarXpert">🚗 CarXpert</a></h3>
      <p>Car marketplace: React client, Express API, Postgres through Drizzle. Listings, favourites, comparisons, dealer and maintenance shops, auth</p>
      <p><code>TypeScript</code> <code>React</code> <code>Express</code> <code>Postgres</code></p>
    </td>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/omarabdhkem/FlashCardAI">🃏 FlashcardAI</a></h3>
      <p>Study sets from PDFs and images, flashcards and chat through Gemini. React client, Express API, Supabase Postgres</p>
      <p><code>TypeScript</code> <code>Gemini</code> <code>Supabase</code></p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/omarabdhkem/kzle-docs">🧠 Kzle</a></h3>
      <p>AI learning workspace, in design: 57 documents of product, architecture and API written before any code</p>
      <p><code>Docs</code> <code>In design</code></p>
    </td>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/losfair/kemu/pull/12">🔧 kemu #12</a></h3>
      <p>Upstream PR to losfair/kemu: forward <code>ppoll</code> to the host so statically linked aarch64 Rust binaries get past startup</p>
      <p><code>Upstream</code> <code>Rust</code> <code>Open</code></p>
    </td>
  </tr>
</table>

<details>
<summary><b>💻 whoami</b></summary>

```console
$ whoami
omar abd al-hakim
$ cat role.txt
full stack developer · ai agents
$ ls ~/projects
barzek    maabar
carxpert  flashcardai
kzle      kemu
```

</details>

<img src="https://capsule-render.vercel.app/api?type=rect&color=0:0b0c11,50:016EEA,100:0b0c11&height=2" width="100%" alt="">

## 🛠️ Tech Stack

<p align="center">
  <img src="https://skillicons.dev/icons?i=ts,react,nodejs,nextjs,postgres,redis,tailwind,aws,cloudflare,py,rust,flutter,vite,docker,git&perline=8" alt="TypeScript, React, Node.js, Next.js, PostgreSQL, Redis, Tailwind CSS, AWS, Cloudflare, Python, Rust, Flutter, Vite, Docker, Git">
</p>

<img src="https://capsule-render.vercel.app/api?type=rect&color=0:0b0c11,50:016EEA,100:0b0c11&height=2" width="100%" alt="">

## 📊 GitHub Stats

<p align="center">
  <img height="165" src="https://raw.githubusercontent.com/omarabdhkem/omarabdhkem/main/assets/stats.svg" alt="GitHub stats">
  <img height="165" src="https://raw.githubusercontent.com/omarabdhkem/omarabdhkem/main/assets/top-langs.svg" alt="Top languages">
</p>
<p align="center">
  <img src="https://streak-stats.demolab.com/?user=omarabdhkem&theme=tokyonight&hide_border=true" alt="Contribution streak">
</p>

## 🐍 Contribution Snake

<p align="center">
  <img src="https://raw.githubusercontent.com/omarabdhkem/omarabdhkem/output/snake.svg" alt="Snake eating my contributions">
</p>

<p align="center">
  <img src="https://komarev.com/ghpvc/?username=omarabdhkem&style=flat-square&color=016EEA&label=Visitors" alt="Visitor count">
</p>

<p align="center">
  <img src="https://readme-typing-svg.demolab.com/?center=true&vCenter=true&color=016EEA&width=600&lines=This+page+is+best+viewed+in+dark+mode.;Hope+you+enjoy!;Now+back+to+coding" alt="Hope you enjoy">
</p>

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0b0c11,100:016EEA&height=100&section=footer" width="100%" alt="">
