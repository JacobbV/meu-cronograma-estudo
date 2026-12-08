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
    await pg.click('[data-qtab=pratica]'); await pg.wait_for_timeout(200)
    for idx in (1,2,3):
        await pg.select_option('#qfM', index=idx); await pg.select_option('#qfN', '10'); await pg.click('[data-qgo]'); await pg.wait_for_timeout(200)
        for k in range(12):
            if not await pg.locator('.qfoco').count(): break
            await pg.locator('[data-qans]').nth(k % 2 if k % 3 else 1).click(); await pg.wait_for_timeout(60)
            await pg.click('[data-qnext]'); await pg.wait_for_timeout(60)
        if await pg.locator('[data-qstop]').count(): await pg.click('[data-qstop]'); await pg.wait_for_timeout(150)
    await pg.click('[data-qtab=stats]'); await pg.wait_for_timeout(300)
    ok(await pg.locator('.hm .hmc').count() > 20, 'mapa de calor mostra os assuntos (tocáveis)')
    txt = await pg.inner_text('main')
    bx = await pg.locator('.pvn').first.bounding_box(); w1 = await pg.locator('.pvn p').first.bounding_box()
    ok(bx and w1 and w1['width'] > bx['width']*0.6, 'card da previsão não fica espremido em colunas')
    ok('Previsão de nota' in txt and 'de 60' in txt, 'previsão de nota usa os 60 itens da prova da PCPE')
    ok('errar não desconta ponto' in txt or 'errar não tira ponto' in txt or 'não desconta ponto' in txt, 'explica que na PCPE errar não desconta ponto')
    ok('Onde investir o tempo' in txt, 'ranking Onde investir o tempo aparece')
    await pg.click('[data-qpeso]'); await pg.wait_for_timeout(200)
    ok(await pg.locator('.pesos .st b').first.inner_text() in ('1','2'), 'botão de peso responde')
    await pg.locator('.hm .hmc').first.click(); await pg.wait_for_timeout(400)
    ok(await pg.locator('.qfoco').count() == 1, 'tocar no mapa de calor abre as questões do assunto')
    await pg.click('[data-qstop]'); await pg.wait_for_timeout(200)
    await pg.click('[data-qtab=stats]'); await pg.wait_for_timeout(300)
    await pg.click('[data-qtab=pratica]'); await pg.wait_for_timeout(200)
    await pg.select_option('#qfN', '10')
    await pg.click('[data-qfraco]') if await pg.locator('[data-qfraco]:not([disabled])').count() else None
    await pg.wait_for_timeout(300)
    if await pg.locator('.qfoco').count():
        ok(True, 'reforço dos pontos fracos monta a sessão'); await pg.click('[data-qstop]'); await pg.wait_for_timeout(200)
    else:
        ok(await pg.locator('[data-qfraco][disabled]').count() == 1, 'reforço desabilitado quando não há ponto fraco')
    await pg.select_option('#qfM', ''); await pg.click('[data-qgo]'); await pg.wait_for_timeout(300)
    await pg.locator('[data-qans]').first.click(); await pg.wait_for_timeout(200)
    ok(await pg.locator('[data-qconf]').count() == 1, 'botão "conferi na fonte" aparece depois de responder')
    await pg.click('[data-qconf]'); await pg.wait_for_timeout(200)
    ok('Conferida por você' in await pg.inner_text('.qfoco'), 'selo "Conferida por você" aparece depois de marcar')
    await pg.click('[data-qstop]'); await pg.wait_for_timeout(200)
    await pg.click('[data-qtab=caderno]'); await pg.wait_for_timeout(300)
    ok(await pg.locator('.cad').count() >= 1, 'Caderno de erros mostra um card por disciplina')
    await pg.locator('.cad').first.click(); await pg.wait_for_timeout(300)
    ok('Caderno de' in await pg.inner_text('main') and await pg.locator('#qcA').count() == 1, 'abrir o caderno mostra filtro de assunto')
    if await pg.locator('[data-qn]').count():
        await pg.fill('[data-qn]', 'confundi o prazo'); await pg.locator('[data-qn]').first.blur(); await pg.wait_for_timeout(300)
        await pg.click('[data-qtab=stats]'); await pg.click('[data-qtab=caderno]'); await pg.wait_for_timeout(300)
        if await pg.locator('.cad').count(): await pg.locator('.cad').first.click(); await pg.wait_for_timeout(300)
        ok('confundi o prazo' in await pg.locator('[data-qn]').first.input_value(), 'anotação do caderno de erros fica salva')
    await pg.click('[data-qtab=stats]'); await pg.wait_for_timeout(300)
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
    await pg.click('[data-qstop]'); await pg.wait_for_timeout(200)
    await pg.click('[data-qtab=stats]'); await pg.wait_for_timeout(300)
    ti = await pg.inner_text('main')
    ok('Previsão de nota' in ti and 'Onde investir o tempo' in ti and 'itens' in ti, 'IBGE: previsão e ranking usam os itens do edital')
    ok(await pg.locator('.pesos .st').count() == 0, 'IBGE: pesos fixos pelo edital (sem botões)')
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
