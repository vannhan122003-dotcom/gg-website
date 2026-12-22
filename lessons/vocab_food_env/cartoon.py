# original flat cartoon for the Food passage: farm -> transport -> waste -> greener farming
def svg():
    o = ['<svg viewBox="0 0 800 260" style="width:100%;height:auto;border-radius:16px;display:block;margin:6px 0 14px" stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round" role="img" aria-label="Cartoon: farm, lorry, food waste, young trees">']
    a = o.append
    for x, sky, ground in ((0, '#bfe6ff', '#8fd06a'), (200, '#ffe3b8', '#c9ccd1'), (400, '#e6dcf5', '#c7a574'), (600, '#c9f1e4', '#6cc36a')):
        a('<rect x="%d" y="0" width="200" height="260" fill="%s" stroke="none"/><path d="M%d 190 q100 -22 200 0 V260 H%d Z" fill="%s" stroke="none"/>' % (x, sky, x, x, ground))

    def face(x, y):
        a('<circle cx="%d" cy="%d" r="3" fill="#1f2937" stroke="none"/><circle cx="%d" cy="%d" r="3" fill="#1f2937" stroke="none"/><path d="M%d %d q7 7 14 0" fill="none"/>' % (x - 8, y, x + 8, y, x - 7, y + 8))
    # 1 farm: sun, cow, crops
    a('<circle cx="42" cy="46" r="22" fill="#ffd43b"/>'); face(42, 42)
    a('<path d="M112 196v24M132 198v24M162 198v24M180 194v24" fill="none" stroke-width="7"/><rect x="100" y="150" width="88" height="50" rx="22" fill="#fff"/><path d="M128 154q18 -6 22 12q-12 14 -26 2z" fill="#374151" stroke="none"/>')
    a('<path d="M90 122l-9 -14M122 122l9 -14" fill="none"/><ellipse cx="106" cy="142" rx="27" ry="28" fill="#fff"/><ellipse cx="106" cy="156" rx="17" ry="11" fill="#f9a8b8"/>'); face(106, 134)
    for x in (24, 46, 68):
        a('<path d="M%d 244v-26m0 8q-12 -2 -12 -14q12 2 12 14m0 -6q12 -2 12 -14q-12 2 -12 14" fill="#4ade80"/>' % x)
    # 2 lorry with smoke
    a('<circle cx="228" cy="112" r="14" fill="#9ca3af"/><circle cx="244" cy="92" r="19" fill="#9ca3af"/><circle cx="268" cy="72" r="23" fill="#9ca3af"/>')
    a('<rect x="222" y="132" width="104" height="66" rx="8" fill="#fff"/><path d="M326 148h34l24 28v22h-58z" fill="#ef4444"/><path d="M332 154h24l15 19h-39z" fill="#bae6fd"/>')
    a('<circle cx="274" cy="160" r="19" fill="#fb923c"/><path d="M274 141q2 -12 14 -12q-2 12 -14 12" fill="#4ade80"/>'); face(274, 158)
    for x in (248, 354):
        a('<circle cx="%d" cy="204" r="17" fill="#374151"/><circle cx="%d" cy="204" r="6" fill="#e5e7eb"/>' % (x, x))
    # 3 bin with thrown-away food
    a('<path d="M452 132h96l-10 98h-76z" fill="#64748b"/><rect x="443" y="118" width="114" height="16" rx="6" fill="#475569" transform="rotate(-9 500 126)"/>')
    a('<path d="M466 118q-18 -46 14 -52q10 26 -14 52" fill="#facc15"/><circle cx="508" cy="92" r="20" fill="#ef4444"/><path d="M526 112l26 -40l14 22z" fill="#fbbf24"/>')
    a('<path d="M484 172l12 6M516 172l-12 6" fill="none"/><circle cx="490" cy="184" r="3" fill="#1f2937"/><circle cx="510" cy="184" r="3" fill="#1f2937"/><path d="M488 206q12 -11 24 0" fill="none"/>')
    a('<path d="M430 96q10 -8 14 4M568 130q10 -6 16 4" fill="none"/>')
    # 4 greener farming: trees, smiling earth, watering can
    for x, y in ((630, 150), (770, 138)):
        a('<rect x="%d" y="%d" width="14" height="52" fill="#a16207"/><circle cx="%d" cy="%d" r="30" fill="#22c55e"/>' % (x - 7, y, x, y - 8))
    a('<circle cx="700" cy="92" r="46" fill="#60a5fa"/><path d="M668 66q22 -8 30 8q-4 18 -24 14q-16 6 -18 -8zM714 98q20 -4 24 8q-8 22 -24 22q-10 -16 0 -30z" fill="#4ade80"/>'); face(700, 92)
    a('<path d="M680 188h40v34h-40zM720 196l24 -12M680 194q-18 4 0 20" fill="#fde047"/><path d="M748 190v8M756 188v8" stroke="#2563eb" fill="none"/>')
    a('<path d="M700 244v-14m0 4q-10 0 -10 -10q10 0 10 10q0 -10 10 -10q0 10 -10 10" fill="#4ade80"/>')
    for x in (200, 400, 600):
        a('<path d="M%d 0V260" stroke="#fff" stroke-width="8" fill="none"/>' % x)
    a('</svg>')
    return ''.join(o)
