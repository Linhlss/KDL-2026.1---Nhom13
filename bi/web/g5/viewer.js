const pageLinks = Array.from(document.querySelectorAll(".page-nav a"));
const sections = Array.from(document.querySelectorAll(".report"));

function selectPage() {
  const activePage = pageLinks.find(link => link.hash === window.location.hash) || pageLinks[0];

  for (const link of pageLinks) {
    if (link === activePage) link.setAttribute("aria-current", "page");
    else link.removeAttribute("aria-current");
  }
  for (const section of sections) {
    section.hidden = "#" + section.id !== activePage.hash;
  }
}

window.addEventListener("hashchange", selectPage);
selectPage();
