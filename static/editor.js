const paper=document.querySelector('#paper');
const commands={B:['bold'],I:['italic'],U:['underline'],H:['formatBlock','h2'],P:['formatBlock','p'],UL:['insertUnorderedList'],OL:['insertOrderedList']};
document.querySelectorAll('[data-format]').forEach(b=>{b.addEventListener('mousedown',e=>e.preventDefault());b.addEventListener('click',()=>{paper.focus();const [cmd,value]=commands[b.dataset.format];document.execCommand(cmd,false,value||null);});});
document.querySelector('#save').addEventListener('submit',()=>{document.querySelector('#content').value=paper.innerHTML;});
