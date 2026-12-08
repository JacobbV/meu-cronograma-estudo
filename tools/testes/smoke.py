"""Testes de fumaça do app no navegador (Playwright + Firebase simulado).
Uso: python3 tools/testes/smoke.py   (sobe um servidor local sozinho)
Falha (exit 1) se algum passo quebrar ou se houver erro de JavaScript."""
import asyncio, os, subprocess, sys, time
from playwright.async_api import async_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..'))
PORTA = 8765
URL = f'http://localhost:{PORTA}/'
falhas = []

def ok(cond, msg):
    print(('  ok  ' if cond else ' FALHA ') + msg)
    if not cond: falhas.append(msg)

async def novo(pw, scheme='dark', sw_versao=None):
    b = await pw.chromium.launch()
    ctx = await b.new_context(viewport={'width': 390, 'height': 844}, has_touch=True, is_mobile=True, color_scheme=scheme)
    async def mock(r): await r.fulfill(path=os.path.join(AQUI, 'mockfb', r.request.url.split('/')[-1]), content_type='application/javascript')
    await ctx.route('**/firebasejs/**', mock)
    await ctx.route('**/fonts.g*/**', lambda r: r.abort())
    if sw_versao:
        async def swfake(r): await r.fulfill(body=f"const C = 'estudos-v{sw_versao}';", content_type='application/javascript')
        await ctx.route('**/sw.js*', swfake)
    pg = await ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    await pg.goto(URL); await pg.wait_for_timeout(600)
    return b, pg, errs

async def entrar(pg):
    await pg.fill('#emailForm [name=email]', 'f@x.com'); await pg.fill('#emailForm [name=senha]', '123456')
    await pg.click('#emailForm button[value=entrar]'); await pg.wait_for_timeout(800)

async def pcpe(pw):
    print('PCPE: login, questões, estatísticas')
    b, pg, errs = await novo(pw); await entrar(pg)
    await pg.click('[data-usar="pcpe-agente-2026"]'); await pg.wait_for_timeout(600)
    if await pg.locator('#bvOk').count(): await pg.click('#bvOk')
    await pg.click('[data-tab=questoes]'); await pg.wait_for_timeout(300)
    ok('questões revisadas por uma pessoa' in await pg.inner_text('main'), 'contador de questões revisadas aparece')
    await pg.click('[data-qtab=pratica]'); await pg.click('[data-qfmt=mc]')
    await pg.select_option('#qfN', '5'); await pg.click('[data-qgo]'); await pg.wait_for_timeout(300)
    ok(await pg.locator('.selo').count() >= 1, 'selo Revisada/Aguardando aparece na questão')
    for _ in range(5):
        await pg.locator('[data-qans]').nth(0).click(); await pg.wait_for_timeout(100)
        await pg.click('[data-qnext]'); await pg.wait_for_timeout(100)
    await pg.click('[data-qstop]'); await pg.wait_for_timeout(200)
    await pg.click('[data-qtab=stats]'); await pg.wait_for_timeout(300)
    ok(await pg.locator('.hm i').count() > 20, 'mapa de calor mostra os assuntos')
    ok('Desempenho' in await pg.inner_text('main') or 'questões' in (await pg.inner_text('main')).lower(), 'tela de estatísticas abre')
    ok(not errs, f'sem erros de JS ({errs})'); await b.close()

async def ibge(pw):
    print('IBGE: concurso da Bia, banco de questões')
    b, pg, errs = await novo(pw)
    await pg.click('#semConta'); await pg.wait_for_timeout(900)
    await pg.fill('#addPerfil [name=n]', 'Bia'); await pg.press('#addPerfil [name=n]', 'Enter'); await pg.wait_for_timeout(600)
    await pg.click('[data-conc="ibge2027"],[data-abrir="ibge2027"]'); await pg.wait_for_timeout(600)
    if await pg.locator('#bvOk').count(): await pg.click('#bvOk')
    await pg.click('[data-tab=questoes]'); await pg.wait_for_timeout(300)
    n = await pg.locator('#qfM option').count()
    ok(n >= 3, f'filtro de matérias tem opções ({n})')
    await pg.click('[data-qgo]'); await pg.wait_for_timeout(300)
    await pg.locator('[data-qans]').nth(0).click(); await pg.wait_for_timeout(200)
    ok(await pg.locator('.qfb, .qcom, [data-qnext]').count() > 0, 'responder mostra comentário/próxima')
    ok(not errs, f'sem erros de JS ({errs})'); await b.close()

async def vitrine(pw):
    print('Vitrine / Novidades')
    for esquema in ('dark', 'light'):
        b, pg, errs = await novo(pw, esquema); await entrar(pg)
        await pg.click('[data-usar="pcpe-agente-2026"]'); await pg.wait_for_timeout(500)
        if await pg.locator('#bvOk').count(): await pg.click('#bvOk')
        await pg.click('.back'); await pg.wait_for_timeout(800)
        ok(await pg.locator('.nv').count() == 1, f'card Novidades aparece ({esquema})')
        for k in ('resumo', 'insc', 'not', 'dicas'):
            await pg.click(f'[data-nvtab={k}]'); await pg.wait_for_timeout(200)
        await pg.click('[data-nvtab=insc]'); await pg.select_option('#rUf', 'PE'); await pg.wait_for_timeout(250)
        await pg.click('[data-nvtoggle]'); await pg.wait_for_timeout(200)
        ok(await pg.locator('.nv-tabs').count() == 0, f'recolher esconde as abas ({esquema})')
        ok(not errs, f'sem erros de JS ({errs})'); await b.close()

async def banner(pw):
    print('Aviso de nova versão')
    b, pg, errs = await novo(pw, sw_versao='9-9-9'); await pg.wait_for_timeout(5000)
    ok(await pg.locator('#upd').count() == 1, 'banner aparece quando o sw.js é mais novo')
    await pg.click('#updX'); ok(await pg.locator('#upd').count() == 0, 'fechar esconde o banner')
    ok(not errs, f'sem erros de JS ({errs})'); await b.close()

async def main():
    srv = subprocess.Popen([sys.executable, '-m', 'http.server', str(PORTA)], cwd=RAIZ, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1)
    try:
        async with async_playwright() as pw:
            for f in (pcpe, ibge, vitrine, banner): await f(pw)
    finally:
        srv.terminate()
    print(f'\n{len(falhas)} falha(s)'); sys.exit(1 if falhas else 0)
asyncio.run(main())
