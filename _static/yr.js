// Scripts for the website. Jupyter Book adds each JS file in _static/ to every page of the book.
// Adapted from yrThinkPython's jb/_static/yr.js (its part "The buttons of the dropdowns of the course's pages").
//
// The buttons of the dropdowns. The build makes each answer and each "Going deeper" section a dropdown: an
// admonition with the class "dropdown" (jb/_ext/yr_answers.py). sphinx-togglebutton adds a click handler to its
// title, and a hint "Click to show" (yr.css hides this hint). This script adds to the title:
// - of every dropdown: the button "Expand/Collapse", which opens or closes this dropdown;
// - of each answer (class yr-answer): also "Expand all" and "Collapse all", which open or close all the answers of
//   the page.
document.addEventListener('DOMContentLoaded', () => {
  if (typeof toggleHidden !== 'function') return;  // sphinx-togglebutton's script did not load: no buttons
  const answers = [];
  const isOpen = (box) => !box.classList.contains('toggle-hidden');
  const setOpen = (box, open) => {
    const toggle = box.querySelector(':scope > .admonition-title > button.toggle-button');
    if (toggle && isOpen(box) !== open) toggleHidden(toggle);  // sphinx-togglebutton's function
  };
  const button = (text, className, action) => {
    const b = document.createElement('button');
    b.type = 'button';
    b.className = 'yr-dd-button ' + className;
    b.textContent = text;
    b.addEventListener('click', (event) => {
      event.stopPropagation();  // the click handler of the title would also open or close the dropdown
      action();
    });
    return b;
  };

  document.querySelectorAll('.admonition.dropdown').forEach((box) => {
    const title = box.querySelector(':scope > .admonition-title');
    if (!title || !title.querySelector('button.toggle-button')) return;
    box.classList.add('yr-dd');
    const group = document.createElement('span');
    group.className = 'yr-dd-group';
    group.append(button('Expand/Collapse', 'yr-dd-main', () => setOpen(box, !isOpen(box))));
    if (box.classList.contains('yr-answer')) {
      answers.push(box);
      group.append(
        button('Expand all', 'yr-dd-all', () => answers.forEach((a) => setOpen(a, true))),
        button('Collapse all', 'yr-dd-all', () => answers.forEach((a) => setOpen(a, false))),
      );
    }
    title.querySelector('button.toggle-button').before(group);
  });
});
