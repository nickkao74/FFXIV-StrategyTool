# -*- coding: utf-8 -*-
"""UWU P4 二運(爆擊之究極幻想 → 亂擊之究極幻想之前)。

⚠ 這支不能單獨執行:由 layout-uwu-p4.py 以 exec 載入,共用它的 SZ / S / check / stack / best / enemy 等工具,
  章節接在一運後半之後、速查卡接在 CARDS 之後。要重跑請執行 layout-uwu-p4.py。

位置來源:影片 fjDJattJTi4 的示意圖量測(_Planning/UWU-P4-二運-整理.md §8);尺寸一律用 BossMod。
"""

def M(x, y):
    """公尺(x 東、y 南)→ 圖上座標。"""
    return [m(x), m(y)]

SZ.update({
    'orb': m(6),                    # 30   P4UltimateAnnihilation.Radius = 6(以太炸彈)
    'weight': m(6),                 # 30   P3WeightOfTheLand SimpleAOEs(6)
    'crush': m(4),                  # 20   FlamingCrush UniformStackSpread(4)
    'eyeIn': m(12), 'eyeOut': m(25),  # 60 / 125 P1EyeOfTheStorm Donut(12, 25)
    'searing': m(14),               # 70   SearingWind spread 14
    'meso': m(3),                   # 15   Mesohigh.Radius = 3
    'diffR': m(18),                 # 90   P4DiffractiveLaser Cone(18, 45°) ⚠ BossMod TODO: verify
    'kb': m(15),                    # 75   VulcanBurst Knockback 15
})

# ── 位置(整理檔 §8)─────────────────────────
UA = M(0, -13)                     # 究極神兵:正北 13m、面向南(§8-3)
ORB = M(3.5, -8)                   # 以太炸彈的出現點:究極神兵的左前腳(§8-5)
W_L, W_R = M(-3.5, -7), M(4, -7)   # 大地之重:左(起手)↔ 右(§8-5)
WEST = M(-14, -7)                  # 沒中灼熱的補師 + D2、D4(§8-2)
SIDE = M(5.8, -12)                 # 「究極神兵側面」(§8-2)
M2P = [0, -86]                     # 2 號標記的集合點
GARUDA_A = M(0, 22.5)              # 迦樓羅:正南場外(§8-2)
TITAN_A = M(-14.5, 13)             # 泰坦:西南場邊(§8-2);鏡像配置在東南
IFRIT_A = at(CENTER, 135, m(22.5))  # 伊弗利特:東南場外(§8-2);鏡像配置在西南
PHI_T = 45                         # 泰坦面向東北(第 1 組的 ±45° 貼著西側與南側場邊,§8-2)
PHI_I = 315                        # 伊弗利特朝西北衝
SOUTH = M(0, 18.5)                 # 灼熱補師的待命點(§8-4)
H2_TETHER = M(0, 11.2)             # 接連線 ②:第 2 組地裂斬(到 y=10.2)與颱風眼(12m)之間(§8-4)

def circle(p, r, color, **kw):
    d = {'type': 'circle', 'at': p if isinstance(p, str) else list(p), 'r': r, 'color': color}
    d.update(kw)
    return d

def eye():
    return {'type': 'donut', 'at': [0, 0], 'rInner': SZ['eyeIn'], 'rOuter': SZ['eyeOut'], 'color': 'void'}

def group(c, roles, spread=0.45, rot=0):
    return stack(c, spread=spread, roles=roles, rot=rot)

def xy(a):
    return [a['x'], a['y']]

ALL = ['MT', 'ST', 'H1', 'H2', 'D1', 'D2', 'D3', 'D4']
OTHERS = ['H1', 'D2', 'D4']        # 沒中灼熱的補師 + D2、D4(圖例:灼熱點 H2)
ua_boss = {'x': UA[0], 'y': UA[1], 'facing': 180}
orb_e = enemy(ORB, '球', 'ultima')
garuda_e = enemy(GARUDA_A, '風', 'wind')
titan_e = enemy(TITAN_A, '土', 'earth', PHI_T)
ifrit_e = enemy(IFRIT_A, '火', 'fire', PHI_I)

# ① 起手
e_start = group(W_L, ALL, spread=0.4)
e_start['D3'] = pt([W_L[0] - 2, W_L[1] + 6])
# ② 大地之重 1:圈留在左邊,人往右
e_right = group(W_R, ALL, spread=0.4)
# ③ 大地之重 2:圈留在右邊,人回左邊;第 3 次點名時烈焰碎擊落下
e_left = group(W_L, ALL, spread=0.4)
# ④ 分攤後散開 + 第 1 顆
e_split = group(WEST, ['H1', 'H2', 'D2', 'D4'], spread=0.6)
e_split['MT'] = pt(ORB)
e_split['ST'] = pt([ORB[0] + 5, ORB[1] - 4])
e_split['D1'] = pt([ORB[0] + 6, ORB[1] + 3])
e_split['D3'] = pt(M(-2, 0))
# ⑤ 飛羽雨 → 2 號標記;MT 折返吃第 2 顆;D3 從東側繞;灼熱補師去正南
e_m2 = group(M2P, ['ST', 'H1', 'D1', 'D2', 'D4'], spread=0.7)
e_m2['MT'] = pt(ORB)
e_m2['D3'] = pt(M(11.5, -5))
e_m2['H2'] = pt(SOUTH)
# ⑥ 泰坦 / 伊弗利特出現:主衝 + 地裂斬第 1 組
e_charge = group(M2P, ['MT', 'ST', 'H1', 'D1', 'D2', 'D3', 'D4'], spread=0.7)
e_charge['H2'] = pt(SOUTH)
ls1 = landslide(TITAN_A, PHI_T)
ls2 = landslide(TITAN_A, PHI_T, second=True)
cyc = [cyclone(IFRIT_A, PHI_I)]
cross = cyclone_cross(PHI_I)
# ⑦ 十字 + 地裂斬第 2 組
_ls2_mirror = landslide(M(14.5, 13), 315, second=True)   # 鏡像配置(泰坦東南)
# MT 十字時的待命點:影片量到 (7.5, -12.3),離鏡像配置的第 2 組地裂斬只有 0.6m → 取兩種配置都安全、最靠近量測值的點
MT_WAIT = best(M(7.5, -12.3), lambda g: stack_safe(g, cross + ls2 + _ls2_mirror, 0.1, ['MT'])
               and math.hypot(g[0] - UA[0], g[1] - UA[1]) > SZ['ultimaHit'] + 4, 'MT 十字時的待命點')
PARTY6 = ['ST', 'H1', 'D1', 'D2', 'D3', 'D4']
CROSS_P = best(M(-9.7, -15.1), lambda g: stack_safe(g, cross + ls2, 0.6, PARTY6), '十字後的落點')
H2_SIDE = best(M(8, 17.2), lambda g: stack_safe(g, cross + ls1 + ls2, 0.1, ['H2']) and g[0] >= 30, '灼熱補師的第 1 段')
e_cross = group(CROSS_P, PARTY6, spread=0.6)
e_cross['MT'] = pt(MT_WAIT)
e_cross['H2'] = pt(H2_SIDE)
# ⑧ 颱風眼 ② + 連線 ② + 第 3 顆
EYE_P = best(M(-5.4, -10.6), lambda g: stack_safe(g, [eye()], 0.45, PARTY6)
             and all(math.hypot(v['x'] - UA[0], v['y'] - UA[1]) > SZ['ultimaHit'] for v in stack(g, 0.45, PARTY6).values()), '颱風眼時的集合點')
e_eye = group(EYE_P, PARTY6, spread=0.45)
e_eye['MT'] = pt(ORB)
e_eye['H2'] = pt(H2_TETHER)
# ⑨ 魔導核爆 + 飛羽雨
e_purge = group([EYE_P[0] + 16, EYE_P[1] + 22], PARTY6, spread=0.45)
e_purge['MT'] = pt(SIDE)
e_purge['H2'] = pt([SOUTH[0] - 16, SOUTH[1] - 6])
feather_purge = [circle(xy(v), SZ['feather'], 'wind', _nocheck=True) for v in e_eye.values() if v is not e_eye['MT'] and v is not e_eye['H2']] + \
                [circle(M(4.3, -9.4), SZ['feather'], 'wind', _nocheck=True), circle(SOUTH, SZ['feather'], 'wind', _nocheck=True)]

E = S(
    id='uwu-p4-annihilation', phase=PHASE_2,
    title='爆擊之究極幻想:大地之重 ×3 → 烈焰碎擊 → 以太炸彈 ×4 → 衝鋒 + 地裂斬 → 魔導核爆',
    body=(
        "究極神兵讀條**爆擊之究極幻想**後消失,重新出現在**正北**;三隻蠻神在場地周圍各放自己的招式。**從讀條到魔導核爆不到 40 秒**,除了以太炸彈(綠球)以外都是已知機制的組合,走位基本上只有一種。\n"
        "### 事前知識:究極神兵的以太與以太炸彈\n"
        "- **究極神兵的以太**滿 100 就狂暴。平常隨時間累積;**有人死亡**、**被以太炸彈的爆炸打到(每人 +1)**都會額外增加\n"
        "- 讀條後,**究極神兵的左前腳(東南側腳邊)**依序出現 **4 顆以太炸彈(綠球)**,約每 6 秒一顆。碰到就爆炸(半徑 6m、數千傷害);放著不管會**朝某個人飄過去**,最後自己爆炸\n"
        "- 吃綠球的人數還決定**終盤紫球連線的長度**:吃的人越多連線越長、越好處理,但以太漲得越快\n"
        "- 本攻略採 **3-1-1-1**:第 1 顆 {{tank:MT}} + {{tank:ST}} + {{dps:D1}},第 2~4 顆 **{{tank:MT}} 單吃**\n"
        "### ① 共通:大地之重 ×3 → 烈焰碎擊\n"
        "- 讀條結束後全員在**究極神兵正前方偏左**集合:正北約 7m、再往西 3~4m({{dps:D3}} 稍微偏南一點)\n"
        "- **大地之重**(半徑 6m)連續點 3 次:全員一起**左 → 右 → 左**交替排掉。**第 3 次時烈焰碎擊(分攤)落下** → 一定要用同樣的方式移動、疊在一起吃\n"
        "- 同時外周有**颱風眼**(環狀,內緣離中心 12m)→ 排大地之重不要排到太外面\n"
        "- 這段期間伊弗利特會對**一名補師**放**灼熱咆哮**(灼熱,30 秒)。⚠ 分攤留下的**詛咒之炎**圖示會閃爍,不要看錯成灼熱\n"
        "- 分攤前後**補師一定要放群補**\n"
        "### ② 分攤之後:五條路線\n"
        "- **沒中灼熱的補師、{{dps:D2}}、{{dps:D4}}**:到**西側**集合(DPS 靠近補師)→ 聽到迦樓羅的叫聲(飛羽雨)就**直直走到 2 號標記**,不用特別排\n"
        "- **{{tank:ST}}、{{dps:D1}}**:往東和 MT 一起吃**第 1 顆綠球**(很痛,開減傷)→ 貼到**究極神兵的東側**(太貼會把近戰擠開)→ 叫聲 → 2 號標記\n"
        "- **{{dps:D3}}(帶低氣壓)**:分攤後立刻**往南走到中央**,單獨接迦樓羅(正南)的**大氣爆發連線 ①** → **從東側繞大圈**到 2 號標記,避開綠球與灼熱補師\n"
        "- **{{tank:MT}}**:吃第 1 顆 → 究極神兵東側 → 叫聲後**折返單吃第 2 顆** → 開衝刺到 2 號標記\n"
        "- **灼熱補師**:確認自己中灼熱後,跟著叫聲到**正南場邊**待命(抵達前先別開衝刺)\n"
        "### ③ 深紅旋風 + 覺醒地裂斬\n"
        "- 大部隊到 2 號標記後,**泰坦與伊弗利特出現在南邊的兩個斜角**(西南 / 東南,**左右隨機**)\n"
        "- 伊弗利特的主衝走斜線,**打不到 2 號標記**;緊接著的**十字**(南北 + 東西,寬 10m)會掃過 → **以主衝為信號,往西大幅移動**\n"
        "  - 十字的寬度大約等於究極神兵的目標圈 → **離開目標圈的範圍就確實躲得掉**\n"
        "  - 伊弗利特在**西南**時主衝不會經過西北,可以提早走;在**東南**時**一定要等主衝結束**\n"
        "  - 泰坦在西南時,貼著西側場邊有一道地裂斬 → **往西不要走過頭**\n"
        "- **{{tank:MT}}**:主衝為信號,跑到**究極神兵的東側、十字範圍外**瞬間待命 → **看到十字出現再去撞第 3 顆**\n"
        "  - 第 3 顆最難:它會朝某人飄,飄向大部隊又太慢吃 → 6 人吃到爆炸、接著魔導核爆就滅團\n"
        "  - 但衝太快會被**灼熱**或**地裂斬**捲到(泰坦在東南時,第 2 組地裂斬會擦過待命點旁邊)\n"
        "- **灼熱補師**:先看泰坦在哪。主衝後**沿著南側那道地裂斬的外緣,往伊弗利特那一側(牠已經衝走)大幅移動**,直到預兆消失 → 再折回正南\n"
        "### ④ 颱風眼 → 大氣爆發連線 ② → 魔導核爆 + 飛羽雨\n"
        "- 外周出現**颱風眼**的紫色預兆 → 大部隊到**究極神兵目標圈與紫色範圍的交界**集合\n"
        "- **灼熱補師**去接迦樓羅的**連線 ②**:**沒有預兆的第 2 組地裂斬會掃過正南約 7m 處**,站在它的南側、颱風眼的內側(正南約 11m)就自然躲得掉\n"
        "  - 灼熱的爆炸與 MT 吃第 3、第 4 顆的時機重疊 → **盡量靠南**;**紫色範圍一消失就退到場邊**\n"
        "  - 連線結算到魔導核爆只有 2~3 秒,原本的血量撐不住 → **事先貼單體盾或瞬補**。其他人能丟單盾給灼熱補師更好\n"
        "- **{{tank:MT}}**:第 4 顆正常撞,撞完**立刻往北**(灼熱緊接著爆)\n"
        "- **魔導核爆讀條一結束就移動**躲飛羽雨:這裡的叫聲常被其他音效蓋掉,不要等聲音。核爆與飛羽雨同時,**邊走邊吃**\n"
        "> 位置依影片示意圖量測,尺寸是 BossMod 的實測值。影片示意圖的範圍普遍比圖上大(灼熱約 20m、綠球約 9m),實際站位請多留一點距離。影片的 A / B / C / D 標記擺在離中心約 7m(本攻略是 3m),影片說的「A 標記左側」「穿過 C 標記」就是上面寫的正北 7m 偏左、正南 7m;2 號、3 號標記兩邊相同。圖例為泰坦西南、伊弗利特東南、灼熱點 H2;另一種配置左右鏡像。"
    ),
    roleNotes={
        'MT': '**綠球全部由你回收**:第 1 顆和 ST、D1 一起 → 究極神兵東側 → 叫聲後折返**單吃第 2 顆** → 開衝刺到 2 號標記 → 主衝為信號到**究極神兵東側、十字外**待命,**看到十字再撞第 3 顆** → 第 4 顆撞完**立刻往北** → 核爆結束的同時躲飛羽雨。',
        'ST': '分攤後往東吃**第 1 顆綠球**(開減傷)→ 究極神兵東側 → 叫聲 → 2 號標記 → 主衝後往西 → 目標圈與紫色範圍的交界 → 核爆結束就移動。',
        'H1 H2': '分攤前後**放群補**,往西集合時確認有沒有中**灼熱**(別把詛咒之炎看錯)。**沒中**:叫聲 → 2 號標記 → 跟大部隊。**中了**:叫聲 → **正南場邊** → 主衝後沿地裂斬外緣往伊弗利特側 → 折回正南約 11m 接**連線 ②** → 紫色範圍消失就退到場邊 → **邊走邊吃核爆**。接連線前先貼盾。',
        'D1': '分攤後往東吃**第 1 顆綠球**(開浴血之類自保)→ 究極神兵東側 → 叫聲 → 2 號標記 → 跟大部隊。',
        'D2 D4': '分攤後到**西側**靠近補師 → 叫聲 → **直走 2 號標記** → 主衝後往西 → 交界集合 → 核爆結束就移動。',
        'D3': '起手稍微偏南。分攤後立刻**往南到中央**單獨接**連線 ①**(要帶低氣壓)→ **從東側繞大圈**到 2 號標記(推薦衝刺)→ 之後跟大部隊。',
    },
    steps=[
        {
            'caption': '爆擊之究極幻想讀條結束:究極神兵重新出現在正北,全員在究極神兵正前方偏左集合(正北約 7m、往西 3~4m;D3 稍微偏南)。接下來 4 顆以太炸彈(綠球)會依序出現在究極神兵的左前腳',
            'boss': ua_boss,
            'actors': e_start,
            'aoes': [orb_e],
            'annotations': [
                {'type': 'text', 'at': [0, -113], 'text': '究極神兵前方偏左集合', 'color': 'yellow'},
                {'type': 'text', 'at': [ORB[0] + 34, ORB[1] + 4], 'text': '綠球出現點', 'color': 'white'},
            ],
        },
        {
            'caption': '大地之重 ①(半徑 6m)落在起手位置 → 全員一起往右。外周同時有颱風眼(內緣離中心 12m),不要排到太外面',
            'boss': ua_boss,
            'actors': e_right,
            'aoes': [circle(W_L, SZ['weight'], 'ice'), eye()],
            'annotations': [
                {'type': 'arrow', 'from': [W_L[0], W_L[1] + 14], 'to': [W_R[0], W_R[1] + 14], 'color': 'white'},
                {'type': 'text', 'at': [0, -113], 'text': '大地之重:左 → 右 → 左', 'color': 'yellow'},
            ],
        },
        {
            'caption': '大地之重 ② 落在右邊 → 全員回到左邊。第 3 次點名的同時烈焰碎擊(分攤,半徑 4m)落下:疊在一起吃,補師放群補。伊弗利特這時對一名補師放灼熱咆哮(圖例:H2)',
            'boss': ua_boss,
            'actors': e_left,
            'aoes': [circle(W_R, SZ['weight'], 'ice'), circle('D2', SZ['crush'], 'fire', _nocheck=True)],
            'markers': [{'type': 'share', 'at': 'D2'}, {'type': 'target', 'at': 'H2'}],
            'annotations': [
                {'type': 'arrow', 'from': [W_R[0], W_R[1] + 14], 'to': [W_L[0], W_L[1] + 14], 'color': 'white'},
                {'type': 'text', 'at': [0, -113], 'text': '第 3 次 = 烈焰碎擊 · 疊好分攤', 'color': 'yellow'},
            ],
        },
        {
            'caption': '分攤後散開:補師與 D2、D4 往西集合;MT、ST、D1 往東吃第 1 顆綠球(爆炸半徑 6m);D3 往南走到中央,單獨接迦樓羅的大氣爆發連線 ①。第 3 個大地之重留在起手位置',
            'boss': ua_boss,
            'actors': e_split,
            'aoes': [circle(W_L, SZ['weight'], 'ice'), circle(ORB, SZ['orb'], 'wind'), orb_e, garuda_e,
                     circle('D3', SZ['meso'], 'wind', _nocheck=True)],
            'tethers': [{'from': GARUDA_A, 'to': 'D3', 'color': 'green'}],
            'annotations': [
                {'type': 'text', 'at': [0, -113], 'text': '綠球 ①:MT + ST + D1', 'color': 'yellow'},
                {'type': 'text', 'at': [-62, 22], 'text': '連線 ①:D3', 'color': 'white'},
            ],
        },
        {
            'caption': '聽到迦樓羅的叫聲(飛羽雨):西側小組與 ST、D1 直直走到 2 號標記,羽毛留在原地。MT 折返單吃第 2 顆綠球後開衝刺跟上;D3 從東側繞大圈;灼熱補師到正南場邊待命(灼熱半徑 14m)',
            'boss': ua_boss,
            'actors': e_m2,
            'aoes': [circle(ORB, SZ['orb'], 'wind'), orb_e, circle('H2', SZ['searing'], 'fire', _nocheck=True)] +
                    [circle(xy(e_split[r]), SZ['feather'], 'wind', _nocheck=True) for r in ('H1', 'D2', 'D4')] +
                    [circle(SIDE, SZ['feather'], 'wind', _nocheck=True)],
            'annotations': [
                {'type': 'arrow', 'from': [WEST[0] + 6, WEST[1] - 8], 'to': [M2P[0] - 12, M2P[1] + 6], 'color': 'white'},
                {'type': 'arcArrow', 'radius': 62, 'startAngle': 100, 'endAngle': 20, 'dir': 'ccw', 'color': 'white'},
                {'type': 'text', 'at': [0, 113], 'text': '綠球 ②:MT 單吃 · 其他人 → 2 號標記', 'color': 'yellow'},
            ],
        },
        {
            'caption': '泰坦與伊弗利特出現在南邊的兩個斜角(左右隨機,圖例:泰坦西南、伊弗利特東南)。伊弗利特的主衝走斜線、泰坦的地裂斬第 1 組貼著西側與南側場邊:2 號標記都打不到。先開好衝刺等主衝',
            'boss': ua_boss,
            'actors': e_charge,
            'aoes': cyc + ls1 + [titan_e, ifrit_e],
            'annotations': [
                {'type': 'text', 'at': [0, -113], 'text': '2 號標記等主衝', 'color': 'yellow'},
                {'type': 'text', 'at': [0, 113], 'text': '另一種配置左右鏡像', 'color': 'white'},
            ],
        },
        {
            'caption': '主衝一結束就動:大部隊往西躲十字(南北 + 東西,寬 10m)與地裂斬第 2 組,不要走過頭。MT 到究極神兵東側、十字外待命,看到十字再去撞第 3 顆綠球。灼熱補師沿南側地裂斬的外緣往伊弗利特那一側移動',
            'boss': ua_boss,
            'actors': e_cross,
            'aoes': cross + ls2 + [orb_e, titan_e],
            'annotations': [
                {'type': 'arrow', 'from': [M2P[0] - 10, M2P[1] + 2], 'to': [CROSS_P[0] + 10, CROSS_P[1] - 2], 'color': 'white'},
                {'type': 'arrow', 'from': [SOUTH[0] + 6, SOUTH[1]], 'to': [H2_SIDE[0] - 6, H2_SIDE[1]], 'color': 'white'},
                {'type': 'text', 'at': [0, -113], 'text': '主衝為信號 · 往西躲十字', 'color': 'yellow'},
            ],
        },
        {
            'caption': '颱風眼(內緣 12m):大部隊到究極神兵目標圈與紫色範圍的交界。MT 撞第 3 顆,6 秒後撞第 4 顆,撞完立刻往北。灼熱補師折回正南約 11m 接連線 ②:剛才沒有預兆的第 2 組地裂斬掃過正南約 7m 處,站在它的南側。紫色範圍一消失就退到場邊',
            'boss': ua_boss,
            'actors': e_eye,
            'aoes': [eye(), circle(ORB, SZ['orb'], 'wind'), orb_e, garuda_e,
                     circle('H2', SZ['searing'], 'fire', _nocheck=True)],
            'tethers': [{'from': GARUDA_A, 'to': 'H2', 'color': 'green'}],
            'annotations': [
                {'type': 'arrow', 'from': [CROSS_P[0] + 4, CROSS_P[1] + 8], 'to': [EYE_P[0] - 4, EYE_P[1] - 8], 'color': 'white'},
                {'type': 'text', 'at': [0, -113], 'text': '綠球 ③④:MT · 連線 ②:灼熱補師', 'color': 'yellow'},
            ],
        },
        {
            'caption': '魔導核爆與飛羽雨同時:核爆讀條一結束,所有人立刻離開原地(叫聲常被蓋掉,不要等聲音)。灼熱補師接完連線到核爆只有 2~3 秒,要事先貼盾;邊走邊吃核爆。之後究極神兵消失、回到中央',
            'boss': ua_boss,
            'actors': e_purge,
            'aoes': feather_purge + [circle('H2', SZ['searing'], 'fire', _nocheck=True)],
            'annotations': [
                {'type': 'arrow', 'from': [EYE_P[0] + 2, EYE_P[1] + 4], 'to': [EYE_P[0] + 12, EYE_P[1] + 18], 'color': 'white'},
                {'type': 'text', 'at': [0, -113], 'text': '核爆讀條結束 = 移動', 'color': 'yellow'},
            ],
        },
    ],
)
check(E['id'], 1, E['steps'][1])
check(E['id'], 2, E['steps'][2])
check(E['id'], 3, E['steps'][3], hit_ok=('MT', 'ST', 'D1'))
check(E['id'], 4, E['steps'][4], hit_ok=('MT',))
check(E['id'], 5, E['steps'][5])
check(E['id'], 6, E['steps'][6])
check(E['id'], 7, E['steps'][7], hit_ok=('MT',))
check(E['id'], 8, E['steps'][8])
# 影片的三個說法,量測改壞就會報錯
_m2 = {'actors': {'P': pt(M2P)}}
if not any(inside(a, tuple(M2P)) for a in cross):
    problems.append('2 號標記應該會被十字打到,但沒有')
if not inside(cyc[0], tuple(CROSS_P)):
    problems.append('伊弗利特在東南時,十字後的落點應該在主衝範圍內(所以要等主衝),但沒有')
if not any(inside(a, tuple(M(0, 6.7))) for a in ls2):
    problems.append('第 2 組地裂斬應該穿過影片的 C 標記(正南 6.7m),但沒有')
if any(inside(a, tuple(H2_TETHER)) for a in ls2 + [eye()]):
    problems.append('灼熱補師接連線 ② 的位置被地裂斬或颱風眼打到')
# 鏡像配置(泰坦東南):MT 的待命點要躲得過第 2 組地裂斬
if any(inside(a, tuple(MT_WAIT)) for a in _ls2_mirror):
    problems.append('鏡像配置:MT 的待命點被第 2 組地裂斬打到')

# ─── F. 二運後半:追蹤射線 → 內側炎柱 → 擴散射線 → 火神爆裂 ─────────
UC = [0, 0]
uc_n = {'x': 0, 'y': 0, 'facing': 0}
f_north = group(M(-6, -8.5), ['H1', 'D1', 'D2', 'D3', 'D4'], spread=0.5)
f_north['MT'] = pt(M(0, -8.5))
f_north['ST'] = pt(M(6.5, -7))
f_north['H2'] = pt(M(-9, -5))
SEAR_LAST = M(0, 11)               # 最後一次灼熱:示意為上一段灼熱補師離開的位置附近
f_laser = dict(f_north)
f_laser['ST'] = pt(M(11, -2))
# 內側光輝炎柱:BossMod 不預測位置、也沒有清楚的截圖 → 中央 1 根 + 斜角 4 根(離中心 8.5m)為示意
INNER = [[0, 0]] + [at(CENTER, a, m(8.5)) for a in (45, 135, 225, 315)]
inner_aoes = [circle(p, SZ['plume'], 'fire') for p in INNER]
f_plume = group(M(0, 16), ['ST', 'H1', 'H2', 'D1', 'D2', 'D3', 'D4'], spread=0.7)
f_plume['MT'] = pt(M(0, -15))
diff = {'type': 'cone', 'at': [0, 0], 'r': SZ['diffR'], 'angle': 0, 'spread': 90, 'color': 'thunder'}
f_diff = group(M(0, 9), ['ST', 'H1', 'H2', 'D1', 'D2', 'D3', 'D4'], spread=0.6)
f_diff['MT'] = pt(M(0, -9))

F = S(
    id='uwu-p4-annihilation-2', phase=PHASE_2,
    title='二運後半:追蹤射線 → 內側光輝炎柱 → 擴散射線 → 火神爆裂',
    body=(
        "魔導核爆後究極神兵消失,回到**正中央**。這一段在**第一次追蹤射線之後,只要究極神兵的 HP 低於 50% 就會直接讀條亂擊之究極幻想**,後面的招式全部跳過 —— 現在的火力通常在這裡就進下一階段。\n"
        "### ① 颱風眼 + 最後一次灼熱\n"
        "- 究極神兵回來後**馬上有颱風眼**(內緣 12m),而且**南邊還會再爆一次灼熱** → 全員**靠北、貼近究極神兵**\n"
        "- 灼熱補師也要記得還有最後一次,別太早回到人群\n"
        "### ② 追蹤射線 ①\n"
        "- 對**二仇**的半徑 4m 強攻擊 → **{{tank:MT}} 把仇恨拉回來**,**{{tank:ST}} 到側邊單獨吃**\n"
        "- 至少留一個 **2 分鐘大減傷**給這一發;有無敵就開\n"
        "- **讀條結束時 HP 低於 50% → 直接進亂擊之究極幻想**。之後採坦克 LB 的打法、不需要留衝刺,**能跳就跳**,不用停手\n"
        "### ③ 沒跳過時:颱風眼 → 內側光輝炎柱 → 擴散射線\n"
        "- 颱風眼之後,**內側**出現光輝炎柱(半徑 8m)→ 往外側躲,但**不要躲到北邊**\n"
        "- **{{tank:MT}} 務必讓究極神兵面向正北**:炎柱之後牠對一仇放**擴散射線**(前方扇形,範圍很大),面向歪掉就會捲到其他人\n"
        "### ④ 颱風眼 + 火神爆裂\n"
        "- **火神爆裂**:以究極神兵為中心**擊退 15m**,同時颱風眼的讀條還在跑(擊退後約 2 秒結算)\n"
        "- 擴散射線之後來不及重新上盾 → **開防擊退**留在內側最穩;沒有防擊退就貼近究極神兵吃擊退,再立刻跑回 12m 以內\n"
        "- 賢者、學者的盾有時扛不住 → 擴散射線之後就喊**開防擊退**\n"
        "### ⑤ 再之後(幾乎不會看到)\n"
        "- 追蹤射線 ② → 颱風眼 + 火神爆裂 → 擴散射線 → 亂擊之究極幻想。當作不會來就好\n"
        "> 內側光輝炎柱的位置是示意(BossMod 不預測、影片沒有清楚的畫面);擴散射線的範圍取自 BossMod(18m、90°),BossMod 自己標記為待驗證。「擊退後跑回 12m 以內」是從 BossMod 的時間軸推出來的,影片只說要開防擊退。"
    ),
    roleNotes={
        'MT': '究極神兵回到中央後**把仇恨拉回來**。炎柱出現後站到**正北**,讓牠**面向正北**單吃擴散射線。火神爆裂開防擊退。',
        'ST': '**追蹤射線 ①** 到側邊單獨吃:至少留 2 分鐘大減傷,有無敵就開。',
        'H1 H2': '開頭全員靠北(灼熱補師注意**最後一次灼熱**)。火神爆裂前**一定要上盾**;擴散射線後來不及補盾就喊開防擊退。',
        'D1 D2 D3 D4': '靠北 → 射線時離 ST 遠一點 → 炎柱時往外側但**不要去北邊** → 火神爆裂**開防擊退**。HP 壓到 50% 以下就直接進下一階段,不用停手。',
    },
    steps=[
        {
            'caption': '究極神兵回到中央。馬上有颱風眼(內緣 12m),南邊還會再爆最後一次灼熱(半徑 14m)→ 全員靠北、貼近究極神兵',
            'boss': uc_n,
            'actors': f_north,
            'aoes': [eye(), circle(SEAR_LAST, SZ['searing'], 'fire')],
            'annotations': [
                {'type': 'text', 'at': [0, -113], 'text': '靠北 · 颱風眼 + 最後一次灼熱', 'color': 'yellow'},
                {'type': 'text', 'at': [0, 113], 'text': '灼熱的位置為示意', 'color': 'yellow'},
            ],
        },
        {
            'caption': '追蹤射線 ①:對二仇的半徑 4m 強攻擊 → MT 拉回仇恨,ST 到側邊單獨吃(留 2 分鐘大減傷,有無敵就開)。讀條結束時 HP 低於 50% 就直接進亂擊之究極幻想',
            'boss': uc_n,
            'actors': f_laser,
            'aoes': [circle('ST', SZ['laser'], 'thunder')],
            'markers': [{'type': 'target', 'at': 'ST'}],
            'annotations': [
                {'type': 'text', 'at': [0, -113], 'text': '追蹤射線:ST 單吃', 'color': 'yellow'},
                {'type': 'text', 'at': [0, 113], 'text': 'HP < 50% → 直接進下一階段', 'color': 'white'},
            ],
        },
        {
            'caption': '沒跳過時:內側出現光輝炎柱(半徑 8m)→ 往外側躲,但不要躲到北邊。MT 站到正北,讓究極神兵面向正北',
            'boss': uc_n,
            'actors': f_plume,
            'aoes': inner_aoes,
            'annotations': [
                {'type': 'text', 'at': [0, -113], 'text': 'MT 正北 · 其他人不要靠北', 'color': 'yellow'},
                {'type': 'text', 'at': [0, 113], 'text': '炎柱位置為示意', 'color': 'yellow'},
            ],
        },
        {
            'caption': '擴散射線:究極神兵對一仇放前方扇形(BossMod:18m、90°),MT 單吃。緊接著颱風眼 + 火神爆裂(擊退 15m)→ 開防擊退留在內側;沒有就貼近吃擊退,再立刻跑回 12m 以內',
            'boss': uc_n,
            'actors': f_diff,
            'aoes': [diff, eye()],
            'markers': [{'type': 'target', 'at': 'MT'}],
            'annotations': [
                {'type': 'knockback', 'at': [0, 0], 'count': 8, 'rInner': 34, 'rOuter': 56, 'color': 'red'},
                {'type': 'text', 'at': [0, -113], 'text': '擴散射線 → 火神爆裂:開防擊退', 'color': 'yellow'},
                {'type': 'text', 'at': [0, 113], 'text': '下一段:亂擊之究極幻想', 'color': 'white'},
            ],
        },
    ],
)
check(F['id'], 0, F['steps'][0])
check(F['id'], 1, F['steps'][1], hit_ok=('ST',))
check(F['id'], 2, F['steps'][2])
check(F['id'], 3, F['steps'][3], hit_ok=('MT',))

CARDS_B = [
    {'id': 'p4-annihilation', 'phase': PHASE_2, 'title': '爆擊之究極幻想', 'tag': '二運', 'color': 'wind', 'points': [
        '究極神兵前方偏左起手:大地之重**左 → 右 → 左**,第 3 次**烈焰碎擊**疊好分攤',
        '補師 + {{dps:D2}} {{dps:D4}} **西** → 叫聲 → **2 號標記**;{{dps:D3}} **往南接連線 ①**,從東側繞',
        '2 號標記等**主衝** → **往西**躲十字(別走過頭)→ **目標圈與紫色範圍的交界**',
        '**魔導核爆讀條一結束就動**(飛羽雨),不要等叫聲',
    ]},
    {'id': 'p4-orbs', 'phase': PHASE_2, 'title': '以太炸彈(綠球)3-1-1-1', 'tag': '坦克', 'color': 'void', 'points': [
        '出現在**究極神兵的左前腳**,約每 6 秒一顆;被炸到的人每人以太 +1',
        '① {{tank:MT}} + {{tank:ST}} + {{dps:D1}} → 究極神兵東側',
        '② MT 叫聲後**折返單吃** → 衝刺到 2 號標記',
        '③ MT 在**東側十字外**待命,**看到十字再撞**;④ 撞完**立刻往北**',
    ]},
    {'id': 'p4-searing', 'phase': PHASE_2, 'title': '二運的灼熱補師', 'tag': '補師', 'color': 'fire', 'points': [
        '西側集合時確認(**詛咒之炎**別看錯)→ 叫聲 → **正南場邊**',
        '主衝後**沿南側地裂斬外緣往伊弗利特側** → 折回正南約 11m',
        '接**連線 ②**(先貼盾)→ 紫色範圍消失就**退到場邊** → **邊走邊吃核爆**',
        '後半開頭還有**最後一次灼熱**',
    ]},
    {'id': 'p4-annihilation-2', 'phase': PHASE_2, 'title': '二運後半', 'tag': '可跳過', 'color': 'thunder', 'points': [
        '開頭全員**靠北**(颱風眼 + 最後一次灼熱)',
        '追蹤射線 ①:{{tank:ST}} 單吃;之後 **HP < 50% 直接進亂擊**',
        '內側炎柱:往外但**不要靠北**;{{tank:MT}} 讓究極神兵**面向正北**吃擴散射線',
        '火神爆裂(擊退 15m):**上盾 + 防擊退**',
    ]},
]
