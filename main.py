from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from pathlib import Path
from urllib.parse import unquote
import mimetypes


ROOT = Path(__file__).parent.resolve()
ASSET_DIR = ROOT / "assets"
HOST = "127.0.0.1"
PORT = 8000


HTML = """<!doctype html>
<html lang="vi">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Hướng dẫn sử dụng hệ thống</title>
  <style>
    :root {
      --ink: #172033;
      --muted: #607089;
      --line: #d8e0ea;
      --soft: #f5f7fa;
      --white: #ffffff;
      --primary: #0b5aa7;
      --primary-dark: #083f79;
      --accent: #b51f2b;
      --shadow: 0 14px 38px rgba(23, 32, 51, .08);
      font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    }

    * { box-sizing: border-box; }
    body {
      margin: 0;
      background: var(--soft);
      color: var(--ink);
      line-height: 1.55;
    }

    button, input { font: inherit; }
    button { cursor: pointer; }

    .header {
      background: var(--white);
      border-bottom: 1px solid var(--line);
    }

    .header-inner {
      width: min(1180px, calc(100% - 32px));
      min-height: 76px;
      margin: 0 auto;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 18px;
    }

    .brand {
      display: flex;
      align-items: center;
      gap: 12px;
      min-width: 0;
      color: inherit;
      text-decoration: none;
    }

    .brand img {
      width: 54px;
      height: 54px;
      object-fit: contain;
      flex: 0 0 auto;
    }

    .brand-title {
      min-width: 0;
    }

    .brand-title strong {
      display: block;
      color: var(--primary-dark);
      font-size: 18px;
      line-height: 1.2;
    }

    .brand-title span {
      display: block;
      color: var(--muted);
      font-size: 13px;
    }

    .search-area {
      position: relative;
      width: min(360px, 100%);
      flex: 0 0 auto;
    }

    .search {
      width: 100%;
      height: 42px;
      border: 1px solid var(--line);
      border-radius: 8px;
      background: #fff;
      padding: 0 12px;
      color: var(--ink);
      outline: none;
    }

    .search:focus {
      border-color: var(--primary);
      box-shadow: 0 0 0 3px rgba(11, 90, 167, .12);
    }

    .intro {
      background: var(--primary-dark);
      color: #fff;
    }

    .intro-inner {
      width: min(1180px, calc(100% - 32px));
      margin: 0 auto;
      padding: 18px 0 16px;
    }

    h1 {
      max-width: 840px;
      margin: 0 0 4px;
      font-size: clamp(20px, 2.2vw, 26px);
      line-height: 1.18;
      letter-spacing: 0;
    }

    .intro p {
      max-width: 980px;
      margin: 0;
      color: rgba(255, 255, 255, .86);
      font-size: 13px;
    }

    main {
      width: min(1180px, calc(100% - 32px));
      margin: 0 auto;
      padding: 24px 0 56px;
    }

    .layout {
      display: grid;
      grid-template-columns: 280px minmax(0, 1fr);
      gap: 18px;
      align-items: start;
    }

    .panel {
      background: var(--white);
      border: 1px solid var(--line);
      border-radius: 8px;
      box-shadow: var(--shadow);
    }

    .systems {
      position: sticky;
      top: 16px;
      overflow: hidden;
    }

    .panel-head {
      padding: 16px 16px 12px;
      border-bottom: 1px solid var(--line);
    }

    .panel-head h2 {
      margin: 0;
      font-size: 18px;
      line-height: 1.25;
    }

    .panel-head p {
      margin: 5px 0 0;
      color: var(--muted);
      font-size: 13px;
    }

    .system-list {
      padding: 8px;
      display: grid;
      gap: 6px;
    }

    .system-btn {
      width: 100%;
      min-height: 54px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      border: 0;
      border-radius: 7px;
      padding: 10px 11px;
      background: transparent;
      color: var(--ink);
      text-align: left;
    }

    .system-btn:hover { background: #eef4fb; }
    .system-btn.active {
      background: var(--primary);
      color: #fff;
    }

    .system-name {
      display: block;
      font-weight: 750;
      line-height: 1.25;
    }

    .system-desc {
      display: block;
      color: var(--muted);
      font-size: 12px;
    }

    .system-btn.active .system-desc { color: rgba(255, 255, 255, .78); }

    .count {
      min-width: 28px;
      height: 28px;
      display: grid;
      place-items: center;
      border-radius: 999px;
      background: #e8edf4;
      color: var(--primary-dark);
      font-size: 13px;
      font-weight: 800;
      flex: 0 0 auto;
    }

    .system-btn.active .count {
      background: rgba(255, 255, 255, .18);
      color: #fff;
    }

    .content {
      min-width: 0;
      display: grid;
      gap: 14px;
    }

    .toolbar {
      padding: 14px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 14px;
    }

    .current h2 {
      margin: 0;
      font-size: 22px;
      line-height: 1.25;
    }

    .current p {
      margin: 4px 0 0;
      color: var(--muted);
      font-size: 14px;
    }

    .type-tabs {
      display: flex;
      flex-wrap: wrap;
      gap: 7px;
      justify-content: flex-end;
    }

    .tab {
      min-height: 34px;
      border: 1px solid var(--line);
      border-radius: 999px;
      padding: 0 12px;
      background: #fff;
      color: var(--muted);
      font-weight: 700;
      font-size: 13px;
    }

    .tab.active {
      background: #fff1f2;
      border-color: #f0b8be;
      color: var(--accent);
    }

    .tab.type-user,
    .badge.type-user {
      background: #eaf4ff;
      border-color: #bdd8f2;
      color: #0b4f8f;
    }

    .tab.type-leader,
    .badge.type-leader {
      background: #fff6d9;
      border-color: #ead081;
      color: #765200;
    }

    .tab.type-it,
    .badge.type-it {
      background: #fff0ed;
      border-color: #f1b7ad;
      color: #a43425;
    }

    .tab.type-all.active {
      background: #f2f5f9;
      border-color: #c7d1de;
      color: var(--primary-dark);
    }

    .tab.type-user.active {
      border-color: #75acd9;
      box-shadow: 0 0 0 3px rgba(11, 90, 167, .11);
    }

    .tab.type-leader.active {
      border-color: #d8ae2f;
      box-shadow: 0 0 0 3px rgba(216, 174, 47, .14);
    }

    .tab.type-it.active {
      border-color: #dc7b6e;
      box-shadow: 0 0 0 3px rgba(164, 52, 37, .11);
    }

    .recommendations {
      display: none;
      position: absolute;
      top: calc(100% + 8px);
      right: 0;
      z-index: 30;
      width: 100%;
      max-height: min(520px, calc(100vh - 118px));
      overflow: hidden;
    }

    .recommendations.show {
      display: block;
    }

    .recommend-head {
      padding: 12px 14px;
      border-bottom: 1px solid var(--line);
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
    }

    .recommend-head h3 {
      margin: 0;
      font-size: 16px;
      line-height: 1.25;
    }

    .recommend-head span {
      color: var(--muted);
      font-size: 13px;
      font-weight: 700;
    }

    .recommend-list {
      display: grid;
      gap: 8px;
      padding: 10px;
      max-height: 430px;
      overflow: auto;
    }

    .recommend-item {
      width: 100%;
      min-height: 58px;
      border: 1px solid var(--line);
      border-radius: 8px;
      padding: 10px 12px;
      display: grid;
      gap: 5px;
      background: #fff;
      color: var(--ink);
      text-align: left;
    }

    .recommend-item:hover {
      border-color: #b8c7da;
      box-shadow: 0 10px 22px rgba(23, 32, 51, .06);
    }

    .recommend-item.system-result {
      background: #eaf3ff;
      border-color: #b8d5f4;
    }

    .recommend-item.video-result {
      background: #fff;
      border-color: #ead7da;
    }

    .recommend-title {
      display: flex;
      align-items: center;
      flex-wrap: wrap;
      gap: 8px;
      font-size: 15px;
      font-weight: 800;
      line-height: 1.25;
    }

    .recommend-note {
      color: var(--muted);
      font-size: 13px;
    }

    .recommend-kind {
      min-height: 24px;
      display: inline-flex;
      align-items: center;
      border-radius: 999px;
      padding: 0 8px;
      font-size: 12px;
      font-weight: 800;
      flex: 0 0 auto;
    }

    .recommend-kind.system-kind {
      background: var(--primary);
      color: #fff;
    }

    .recommend-kind.video-kind {
      background: #fff1f2;
      color: var(--accent);
    }

    .system-chip {
      min-height: 24px;
      display: inline-flex;
      align-items: center;
      border-radius: 999px;
      padding: 0 8px;
      background: #eef4fb;
      color: var(--primary-dark);
      font-size: 12px;
      font-weight: 800;
      flex: 0 0 auto;
    }

    .video-grid {
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 14px;
    }

    .video-card {
      overflow: hidden;
    }

    .video-frame {
      width: 100%;
      aspect-ratio: 16 / 9;
      border: 0;
      display: block;
      background: #111827;
    }

    .video-body {
      padding: 14px;
    }

    .video-body h3 {
      margin: 0 0 6px;
      font-size: 17px;
      line-height: 1.28;
    }

    .video-body p {
      margin: 0;
      color: var(--muted);
      font-size: 14px;
    }

    .video-meta {
      margin-top: 12px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      color: var(--muted);
      font-size: 13px;
    }

    .badge {
      min-height: 26px;
      display: inline-flex;
      align-items: center;
      border: 1px solid transparent;
      border-radius: 999px;
      padding: 0 9px;
      background: #eef4fb;
      color: var(--primary-dark);
      font-weight: 750;
    }

    .empty {
      display: none;
      padding: 22px;
      color: var(--muted);
      text-align: center;
    }

    @media (max-width: 900px) {
      .header-inner {
        display: grid;
        padding: 12px 0;
      }

      .search-area { width: 100%; }
      .recommendations {
        left: 0;
        right: auto;
        width: 100%;
      }
      .layout { grid-template-columns: 1fr; }
      .systems { position: static; }
      .toolbar { display: grid; }
      .type-tabs { justify-content: flex-start; }
    }

    @media (max-width: 640px) {
      .video-grid { grid-template-columns: 1fr; }
      .brand-title strong { font-size: 16px; }
      .intro-inner { padding: 14px 0; }
      .system-list {
        grid-template-columns: 1fr;
      }
    }
  </style>
</head>
<body>
  <header class="header">
    <div class="header-inner">
      <a class="brand" href="/" aria-label="Tải lại trang chủ">
        <img src="/assets/logoVKS_macbook.PNG" alt="Logo VKS">
        <div class="brand-title">
          <strong>Viện kiểm sát nhân dân tối cao</strong>
          <span>Trung tâm công nghệ và dữ liệu số -  Cục thống kê tội phạm và chuyển đổi số</span>
        </div>
      </a>
      <div class="search-area">
        <input id="searchInput" class="search" type="search" placeholder="Tìm video hoặc hệ thống..." autocomplete="off">
        <div id="recommendations" class="panel recommendations">
          <div class="recommend-head">
            <h3>Gợi ý tìm kiếm</h3>
            <span id="recommendCount"></span>
          </div>
          <div id="recommendList" class="recommend-list"></div>
        </div>
      </div>
    </div>
  </header>

  <section class="intro">
    <div class="intro-inner">
      <h1>Trung tâm hướng dẫn sử dụng phần mềm</h1>
      <p>Danh sách các hệ thống đang sử dụng tại đơn vị, kèm video hướng dẫn theo từng nhóm thao tác để cán bộ tra cứu nhanh.</p>
    </div>
  </section>

  <main>
    <div class="layout">
      <aside class="panel systems">
        <div class="panel-head">
          <h2>Danh sách hệ thống</h2>
          <p>Chọn một hệ thống để xem video tương ứng.</p>
        </div>
        <div id="systemList" class="system-list"></div>
      </aside>

      <section class="content">
        <div class="panel toolbar">
          <div class="current">
            <h2 id="currentTitle"></h2>
            <p id="currentDesc"></p>
          </div>
          <div id="typeTabs" class="type-tabs" aria-label="Lọc theo loại hướng dẫn"></div>
        </div>

        <div id="videoGrid" class="video-grid"></div>
        <div id="emptyState" class="panel empty">Không có video phù hợp với bộ lọc hiện tại.</div>
      </section>
    </div>
  </main>

  <script>
    const systems = [
      {
        id: "quan-ly-nhan-su",
        name: "Quản lý nhân sự",
        desc: "Hồ sơ cán bộ, đơn vị, chức vụ, phân quyền",
        videos: [
          {
            title: "Tổng quan hệ thống Quản lý nhân sự",
            type: "Người dùng",
            duration: "04:20",
            note: "Giới thiệu màn hình chính, danh mục hồ sơ và các khu vực thường dùng.",
            url: "https://www.youtube.com/embed/dQw4w9WgXcQ"
          },
          {
            title: "Đăng nhập và cập nhật thông tin tài khoản",
            type: "Lãnh đạo",
            duration: "03:10",
            note: "Hướng dẫn đăng nhập, đổi mật khẩu và kiểm tra thông tin người dùng.",
            url: "https://www.youtube.com/embed/dQw4w9WgXcQ"
          },
          {
            title: "Thêm mới và cập nhật hồ sơ cán bộ",
            type: "IT chuyên trách",
            duration: "08:45",
            note: "Tạo hồ sơ, nhập thông tin bắt buộc, chỉnh sửa và lưu dữ liệu.",
            url: "https://www.youtube.com/embed/dQw4w9WgXcQ"
          }
        ]
      },
      {
        id: "quan-ly-cong-viec",
        name: "Quản lý công việc",
        desc: "Giao việc, theo dõi tiến độ, xử lý nhiệm vụ",
        videos: [
          {
            title: "Tổng quan hệ thống Quản lý công việc",
            type: "Người dùng",
            duration: "04:05",
            note: "Giới thiệu bảng điều khiển, danh sách việc và trạng thái xử lý.",
            url: "https://www.youtube.com/embed/dQw4w9WgXcQ"
          },
          {
            title: "Tạo mới và giao việc",
            type: "IT chuyên trách",
            duration: "07:30",
            note: "Tạo đầu việc, chọn người xử lý, đặt hạn hoàn thành và gửi giao việc.",
            url: "https://www.youtube.com/embed/dQw4w9WgXcQ"
          },
          {
            title: "Theo dõi tiến độ công việc",
            type: "Lãnh đạo",
            duration: "05:15",
            note: "Lọc công việc theo trạng thái, hạn xử lý và xuất danh sách tổng hợp.",
            url: "https://www.youtube.com/embed/dQw4w9WgXcQ"
          }
        ]
      },
      {
        id: "nen-tang-an-cong-ich",
        name: "Nền tảng án công ích",
        desc: "Quản lý thông tin án, hồ sơ và dữ liệu liên quan",
        videos: [
          {
            title: "Tổng quan Nền tảng án công ích",
            type: "Người dùng",
            duration: "04:40",
            note: "Giới thiệu các phân hệ chính và cách tra cứu thông tin.",
            url: "https://www.youtube.com/embed/dQw4w9WgXcQ"
          },
          {
            title: "Nhập và cập nhật hồ sơ án",
            type: "IT chuyên trách",
            duration: "09:20",
            note: "Hướng dẫn nhập hồ sơ, kiểm tra dữ liệu và lưu thông tin.",
            url: "https://www.youtube.com/embed/dQw4w9WgXcQ"
          },
          {
            title: "Tra cứu và tổng hợp dữ liệu",
            type: "Lãnh đạo",
            duration: "05:50",
            note: "Lọc dữ liệu theo điều kiện và xem kết quả tổng hợp.",
            url: "https://www.youtube.com/embed/dQw4w9WgXcQ"
          }
        ]
      },
      {
        id: "hop-khong-giay",
        name: "Họp không giấy",
        desc: "Lịch họp, tài liệu họp, biểu quyết và kết luận",
        videos: [
          {
            title: "Tổng quan hệ thống Họp không giấy",
            type: "Người dùng",
            duration: "03:55",
            note: "Giới thiệu lịch họp, phòng họp, tài liệu và thông báo.",
            url: "https://www.youtube.com/embed/dQw4w9WgXcQ"
          },
          {
            title: "Tạo lịch họp và gửi tài liệu",
            type: "IT chuyên trách",
            duration: "07:05",
            note: "Tạo cuộc họp, thêm thành phần tham dự và đính kèm tài liệu.",
            url: "https://www.youtube.com/embed/dQw4w9WgXcQ"
          },
          {
            title: "Tham gia họp và xem tài liệu",
            type: "IT chuyên trách",
            duration: "06:10",
            note: "Mở cuộc họp, xem tài liệu, ghi chú và theo dõi kết luận.",
            url: "https://www.youtube.com/embed/dQw4w9WgXcQ"
          }
        ]
      },
      {
        id: "luyen-ai",
        name: "LuyệnAI",
        desc: "Trợ lý AI, luyện tập nghiệp vụ, hỏi đáp tài liệu",
        videos: [
          {
            title: "Tổng quan LuyệnAI",
            type: "Người dùng",
            duration: "04:00",
            note: "Giới thiệu giao diện, nhóm chức năng và phạm vi hỗ trợ.",
            url: "https://www.youtube.com/embed/dQw4w9WgXcQ"
          },
          {
            title: "Đăng nhập và bắt đầu phiên luyện tập",
            type: "Lãnh đạo",
            duration: "03:25",
            note: "Hướng dẫn truy cập, chọn nội dung luyện tập và bắt đầu sử dụng.",
            url: "https://www.youtube.com/embed/dQw4w9WgXcQ"
          },
          {
            title: "Hỏi đáp tài liệu và xem kết quả",
            type: "IT chuyên trách",
            duration: "08:30",
            note: "Cách đặt câu hỏi, đọc phản hồi và lưu lại nội dung quan trọng.",
            url: "https://www.youtube.com/embed/dQw4w9WgXcQ"
          }
        ]
      },
      {
        id: "quan-ly-cong-viec-tap-huan",
        name: "Quản lý công việc (Tập huấn)",
        desc: "Môi trường tập huấn nghiệp vụ quản lý công việc",
        videos: [
          {
            title: "Tổng quan môi trường tập huấn",
            type: "Người dùng",
            duration: "04:15",
            note: "Giới thiệu dữ liệu mẫu, tài khoản tập huấn và phạm vi thao tác.",
            url: "https://www.youtube.com/embed/dQw4w9WgXcQ"
          },
          {
            title: "Bài thực hành tạo và giao việc",
            type: "IT chuyên trách",
            duration: "10:00",
            note: "Thực hành theo tình huống mẫu từ tạo việc đến cập nhật tiến độ.",
            url: "https://www.youtube.com/embed/dQw4w9WgXcQ"
          },
          {
            title: "Bài thực hành tổng hợp báo cáo",
            type: "Lãnh đạo",
            duration: "06:45",
            note: "Thực hành lọc danh sách công việc và xem kết quả tổng hợp.",
            url: "https://www.youtube.com/embed/dQw4w9WgXcQ"
          }
        ]
      }
    ];

    const allTypes = ["Tất cả", "Người dùng", "Lãnh đạo", "IT chuyên trách"];
    const systemList = document.querySelector("#systemList");
    const typeTabs = document.querySelector("#typeTabs");
    const videoGrid = document.querySelector("#videoGrid");
    const emptyState = document.querySelector("#emptyState");
    const currentTitle = document.querySelector("#currentTitle");
    const currentDesc = document.querySelector("#currentDesc");
    const searchInput = document.querySelector("#searchInput");
    const recommendations = document.querySelector("#recommendations");
    const recommendList = document.querySelector("#recommendList");
    const recommendCount = document.querySelector("#recommendCount");

    let selectedSystem = systems[0].id;
    let selectedType = "Tất cả";

    function typeClass(type) {
      return {
        "Tất cả": "type-all",
        "Người dùng": "type-user",
        "Lãnh đạo": "type-leader",
        "IT chuyên trách": "type-it"
      }[type] || "";
    }

    function renderSystems() {
      systemList.innerHTML = systems.map((system) => `
        <button class="system-btn ${system.id === selectedSystem ? "active" : ""}" data-system="${system.id}" type="button">
          <span>
            <span class="system-name">${system.name}</span>
            <span class="system-desc">${system.desc}</span>
          </span>
          <span class="count">${system.videos.length}</span>
        </button>
      `).join("");

      document.querySelectorAll(".system-btn").forEach((button) => {
        button.addEventListener("click", () => {
          selectedSystem = button.dataset.system;
          selectedType = "Tất cả";
          render();
        });
      });
    }

    function renderTypes(system) {
      const available = allTypes.filter((type) => type === "Tất cả" || system.videos.some((video) => video.type === type));
      typeTabs.innerHTML = available.map((type) => `
        <button class="tab ${typeClass(type)} ${type === selectedType ? "active" : ""}" data-type="${type}" type="button">${type}</button>
      `).join("");

      document.querySelectorAll(".tab").forEach((button) => {
        button.addEventListener("click", () => {
          selectedType = button.dataset.type;
          render();
        });
      });
    }

    function renderVideos(system) {
      const query = searchInput.value.trim().toLowerCase();
      const videos = system.videos.filter((video) => {
        const matchesType = selectedType === "Tất cả" || video.type === selectedType;
        const text = `${system.name} ${system.desc} ${video.title} ${video.type} ${video.note}`.toLowerCase();
        const matchesSearch = !query || text.includes(query);
        return matchesType && matchesSearch;
      });

      videoGrid.innerHTML = videos.map((video) => `
        <article class="panel video-card">
          <iframe class="video-frame" src="${video.url}" title="${video.title}" allowfullscreen loading="lazy"></iframe>
          <div class="video-body">
            <h3>${video.title}</h3>
            <p>${video.note}</p>
            <div class="video-meta">
              <span class="badge ${typeClass(video.type)}">${video.type}</span>
              <span>${video.duration}</span>
            </div>
          </div>
        </article>
      `).join("");

      emptyState.style.display = videos.length ? "none" : "block";
    }

    function renderRecommendations() {
      const query = searchInput.value.trim().toLowerCase();
      if (!query) {
        recommendations.classList.remove("show");
        recommendList.innerHTML = "";
        recommendCount.textContent = "";
        return;
      }

      const systemResults = systems
        .filter((system) => `${system.name} ${system.desc}`.toLowerCase().includes(query))
        .map((system) => ({ kind: "system", system }));

      const videoResults = systems.flatMap((system) => (
        system.videos
          .filter((video) => `${system.name} ${system.desc} ${video.title} ${video.type} ${video.note}`.toLowerCase().includes(query))
          .map((video) => ({ kind: "video", system, video }))
      ));

      const results = [...systemResults, ...videoResults].slice(0, 8);
      recommendations.classList.add("show");
      recommendCount.textContent = results.length ? `${results.length} kết quả` : "0 kết quả";

      if (!results.length) {
        recommendList.innerHTML = `<div class="recommend-item"><span class="recommend-note">Không có gợi ý phù hợp.</span></div>`;
        return;
      }

      recommendList.innerHTML = results.map((result) => {
        if (result.kind === "system") {
          return `
            <button class="recommend-item system-result" data-system="${result.system.id}" data-kind="system" type="button">
              <span class="recommend-title">
                <span class="recommend-kind system-kind">Hệ thống</span>
                ${result.system.name}
              </span>
              <span class="recommend-note">${result.system.desc}</span>
            </button>
          `;
        }

        return `
          <button class="recommend-item video-result" data-system="${result.system.id}" data-type="${result.video.type}" data-kind="video" type="button">
            <span class="recommend-title">
              <span class="recommend-kind video-kind">Video</span>
              ${result.video.title}
              <span class="system-chip">${result.system.name}</span>
            </span>
            <span class="recommend-note">${result.video.type} - ${result.video.duration} - ${result.video.note}</span>
          </button>
        `;
      }).join("");

      document.querySelectorAll(".recommend-item[data-system]").forEach((button) => {
        button.addEventListener("click", () => {
          selectedSystem = button.dataset.system;
          selectedType = button.dataset.kind === "video" ? button.dataset.type : "Tất cả";
          searchInput.value = "";
          render();
        });
      });
    }

    function render() {
      const system = systems.find((item) => item.id === selectedSystem);
      currentTitle.textContent = system.name;
      currentDesc.textContent = system.desc;
      renderSystems();
      renderTypes(system);
      renderRecommendations();
      renderVideos(system);
    }

    searchInput.addEventListener("input", render);
    render();
  </script>
</body>
</html>
"""


class SiteHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.handle_request(send_body=True)

    def do_HEAD(self):
        self.handle_request(send_body=False)

    def handle_request(self, send_body):
        path = unquote(self.path.split("?", 1)[0])
        if path in ("/", "/index.html"):
            self.respond(HTML.encode("utf-8"), "text/html; charset=utf-8", send_body)
            return

        if path.startswith("/assets/"):
            self.serve_asset(path.removeprefix("/assets/"), send_body)
            return

        self.send_error(404, "Không tìm thấy trang")

    def serve_asset(self, relative_path, send_body):
        safe_path = Path(relative_path)
        if safe_path.is_absolute() or ".." in safe_path.parts:
            self.send_error(403)
            return

        file_path = ASSET_DIR / safe_path
        if not file_path.is_file():
            self.send_error(404)
            return

        content_type = mimetypes.guess_type(file_path.name)[0] or "application/octet-stream"
        self.respond(file_path.read_bytes(), content_type, send_body)

    def respond(self, body, content_type, send_body=True):
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        if send_body:
            self.wfile.write(body)

    def log_message(self, format, *args):
        print("%s - %s" % (self.address_string(), format % args))


def run():
    server = ThreadingHTTPServer((HOST, PORT), SiteHandler)
    print(f"Website dang chay tai http://{HOST}:{PORT}")
    print("Nhan Ctrl+C de dung server.")
    server.serve_forever()


if __name__ == "__main__":
    run()
