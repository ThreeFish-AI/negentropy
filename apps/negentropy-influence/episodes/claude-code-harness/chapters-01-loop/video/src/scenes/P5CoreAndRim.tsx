/** P5 收束与工具演进（p5-01..p5-06，3 镜）——分镜 5-A…5-C（storyboard v6）。
 *
 *  ★ 镜界沿 narration 幕内 3 beat：5-A p5-01 / 5-B p5-02..04 / 5-C p5-05..06
 *    （联缀覆盖本幕全部句）。本集零建图（storyboard 建图轮决策），
 *    故本幕无 ArchifyRecap 挂载。v5：三串命令取源页原词 cat / echo / find。
 *  ★ 5-A 金句卡与口播 p5-01 逐字重合是 storyboard 已豁免的刻意复述
 *    （caption-dup-ok：收束定格仪式，同幕回扣豁免先例），照做。
 *  ★ 5-B Visual Lock：手为灰色（theme.dim＝能力受限语义）；命令串以断裂态
 *    呈现（中段断落 + 碎屑飘落，warn＝退化语义），禁显示为可运行成功态；
 *    下期卡只含工具箱剪影，不点机制名、不预告内容。
 *  ★ 5-C 署源卡（尾部署源位，RSI I-080 豁免）：卡面 ≤3 行信息（信源名 /
 *    仓库地址 / MIT 角注）；p5-06 漂移警示由口播承载、卡面零复述；主行 56px
 *    ≥44、次行 28px ≥26（可读阈值）；全片在此卡收束（黑场前最后画面）。
 *  ★ 尾幕渐黑（红线四，实现形态照 claude-code-concurrency P6ReconRules）：窗
 *    取末 beat 总时长（p5-05..p5-06 之和）——其终点即本幕终点，勿改用末句
 *    单句窗（长黑屏教训：useFadeOut 只吃窗尾 36 帧，窗缩短≠起点不变）。
 *  ★ 收尾版式不挂 SceneTag（旧系列 P5/P6 让位收尾版式先例；系列身份由署源
 *    卡收束）。句内词落位一律按句时长比例推导，禁写死帧数。
 */
import React from 'react';
import {AbsoluteFill, Sequence, useCurrentFrame} from 'remotion';
import {theme} from '../design/theme';
import {beatWindow} from '../timing';
import type {SceneRange} from '../types';
import {LoopRing, Panel, type RingNode} from '../components/motifs';
import {
  DUR,
  clamp01,
  useBreathe,
  useDim,
  useDraw,
  useEnter,
  useFadeOut,
  useImpulse,
  useProgress,
  usePushIn,
  useShake,
} from '../motion';

// ── 本幕通用 ────────────────────────────────────────────────────────────

/** hex + 动态透明度（帧驱动，无随机；effects 通道恒不过冲）。 */
const withAlpha = (hex: string, a: number): string =>
  `${hex}${Math.round(clamp01(a) * 255)
    .toString(16)
    .padStart(2, '0')}`;

/** 本集环体五站（P1 五步的同构缩微；labels 恒关——缩微态只读轮廓不读字） */
const EMBLEM_NODES: RingNode[] = [0, 1, 2, 3, 4].map((i) => ({
  label: `station-${i}`,
  angle: -90 + i * 72,
}));

// ── 5-A 环体定格收束 + 金句卡（caption-dup-ok 豁免） ────────────────────

/** 金句关键词：重读排版（字重/字号差）+ 词落位各压一拍（一次性脉冲 + 常驻辉光） */
const KeyWord: React.FC<{at: number; children: React.ReactNode}> = ({at, children}) => {
  const pop = useImpulse({at, dur: DUR.f6, peak: 0.07});
  const glow = useProgress(at, DUR.f5);
  return (
    <span
      style={{
        fontSize: 68,
        fontWeight: 700,
        color: theme.core,
        display: 'inline-block',
        transform: `scale(${1 + pop})`,
        textShadow: glow > 0.01 ? `0 0 ${22 * glow}px ${withAlpha(theme.core, 0.5)}` : 'none',
      }}
    >
      {children}
    </span>
  );
};

const QuoteShot: React.FC<{at01: number; dur01: number}> = ({at01, dur01}) => {
  // 背景：环体+外圈同构缩微、定格不转（收束态水印；金句卡为唯一主体）
  const ringO = useProgress(at01, DUR.f5);
  const card = useEnter('pop', {at: at01 + 6, dur: DUR.f6});
  // 收束重音镜 Ken Burns 兜底（§1.2：静态结论卡长推，分镜未注 camera static；
  // usePushIn 自带 decelerate 缓动， sanctioned 长周期档）
  const push = usePushIn(at01, {scale: 0.04, dur: Math.max(DUR.f6, dur01)});
  // 词落位：p5-01「核心」约 30%、「坚固外圈」约 78%（句首「一句话收束」铺垫后；
  // narration v5 改稿后口播为「核心永远不长大…坚固外圈」，卡文同步——豁免前提「逐字重合」重新成立）
  const coreAt = at01 + Math.round(dur01 * 0.3);
  const rimAt = at01 + Math.round(dur01 * 0.78);
  // 「坚固外圈」词位：背景虚线圆应答一拍（词与图形所指绑定——外圈就在画面上）
  const rimPulse = useImpulse({at: rimAt, dur: DUR.f6});
  return (
    <AbsoluteFill>
      <div
        style={{
          position: 'absolute',
          inset: 0,
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          opacity: ringO * 0.3,
          transform: push,
        }}
      >
        <div style={{position: 'relative', width: 720, height: 720}}>
          <LoopRing size={720} nodes={EMBLEM_NODES} dimNodes showExit={false} showLabels={false} />
          {/* 外圈（4-D 保险丝层同构）：像素 dasharray 虚线圆——与环体的 pathLength
              描线分属不同元素（红线三）；「坚固外圈」词位 opacity/strokeWidth 应答一拍 */}
          <svg
            width={720}
            height={720}
            viewBox="0 0 720 720"
            style={{position: 'absolute', left: 0, top: 0, overflow: 'visible'}}
          >
            <circle
              cx={360}
              cy={360}
              r={336}
              fill="none"
              stroke={theme.dim}
              strokeWidth={3 + 1.5 * rimPulse}
              strokeDasharray="10 12"
              opacity={0.8 + 0.2 * rimPulse}
            />
          </svg>
        </div>
      </div>
      <div
        style={{
          position: 'absolute',
          inset: 0,
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          opacity: card.opacity,
          transform: `${card.transform} ${push}`,
        }}
      >
        <Panel accent={theme.core} style={{padding: '58px 78px'}}>
          <div
            style={{
              fontFamily: theme.serif,
              fontSize: 54,
              color: theme.text,
              lineHeight: 1.25,
              whiteSpace: 'nowrap',
            }}
          >
            <KeyWord at={coreAt}>{'核心'}</KeyWord>
            {'永远不长大，长大的是'}
            <KeyWord at={rimAt}>{'坚固外圈'}</KeyWord>
          </div>
        </Panel>
      </div>
    </AbsoluteFill>
  );
};

// ── 5-B bash 单手：灰手 + 三串断裂命令（cat/echo/find）+ 下期卡 ─────────

/** 简笔手（stroke-only，灰＝能力受限语义）：掌 + 三道指缝 + 拇指 */
const HAND_GLYPH = (c: string) => (
  <g fill="none" stroke={c} strokeLinecap="round" strokeLinejoin="round">
    <path
      d="M34 62 Q28 26 64 18 Q102 10 136 24 Q162 34 158 62 Q154 92 112 100 Q66 108 42 94 Q32 86 34 62 Z"
      strokeWidth={5}
    />
    <path d="M66 20 Q60 46 65 74 M98 14 Q92 42 97 72 M128 22 Q123 46 127 70" strokeWidth={4} />
    <path d="M34 68 Q10 76 12 94 Q14 108 36 102" strokeWidth={5} />
  </g>
);

/** 工具箱剪影（Visual Lock：只剪影、不点机制名、不预告内容）——开口手提箱 + 两件无名工具出头 */
const TOOLBOX_GLYPH = (c: string) => (
  <g>
    <path d="M30 58 L138 58 L126 100 L42 100 Z" fill={c} />
    <path d="M60 58 Q60 34 84 34 Q108 34 108 58" fill="none" stroke={c} strokeWidth={8} strokeLinecap="round" />
    <g transform="rotate(-16 58 42)">
      <rect x={54} y={26} width={9} height={34} rx={3} fill={c} />
      <circle cx={58.5} cy={21} r={7} fill={c} />
    </g>
    <g transform="rotate(14 108 39)">
      <rect x={104} y={20} width={9} height={40} rx={3} fill={c} />
      <rect x={100} y={10} width={17} height={11} rx={2} fill={c} />
    </g>
  </g>
);

/** 手拼命令串：三段错峰「拼装」入场（先拼后断——「拼」本身是口播讲两遍、
 *  画面该演的过程；gl-notes §4.1 机制内核=意图→shell 语法的翻译损耗），
 *  落位停在三段微错位（拼凑感＝非成功可运行态），breakAt 中段断落 + 碎屑飘落 */
const CmdString: React.FC<{
  top: number;
  at: number;
  breakAt: number;
  segs: readonly [string, string, string];
  wobble: readonly [number, number, number];
  midX: number;
  err?: string;
}> = ({top, at, breakAt, segs, wobble, midX, err}) => {
  const frame = useCurrentFrame();
  const fall = useProgress(breakAt, 30, 'accelerate');
  const gone = useProgress(breakAt + 6, 24);
  const gap = useProgress(breakAt, DUR.f5);
  const errIn = useEnter('pop', {at: breakAt + 8, dur: DUR.f4});
  // 三段拼装：各带小横移滑入（±14px）、每段隔 f3 错峰；落位停在静态 wobble 上
  const segIn0 = useProgress(at, DUR.f4);
  const segIn1 = useProgress(at + DUR.f3, DUR.f4);
  const segIn2 = useProgress(at + 2 * DUR.f3, DUR.f4);
  const segIn = [segIn0, segIn1, segIn2];
  const segShift = (i: number) => (i === 1 ? 14 : -14) * (1 - segIn[i]);
  // 碎片（断口处三片、固定偏移错峰——无随机）：纯函数进度，不进 hook
  const bits = [0, 1, 2].map((i) => {
    const p = clamp01((frame - (breakAt + 4 + i * 3)) / 26);
    const e = p * p;
    return {dx: midX + 6 + i * 24 + e * (12 - i * 5), dy: 8 + e * (112 + i * 28), o: 1 - p, s: 6 - i};
  });
  return (
    <div
      style={{
        position: 'absolute',
        left: 872,
        top,
        fontFamily: theme.mono,
        fontSize: 30,
        whiteSpace: 'nowrap',
      }}
    >
      <span
        style={{
          display: 'inline-block',
          opacity: segIn[0],
          transform: `translate(${-gap * 10 + segShift(0)}px, ${wobble[0]}px)`,
        }}
      >
        {segs[0]}
      </span>
      <span
        style={{
          display: 'inline-block',
          color: fall > 0 ? theme.warn : theme.text,
          opacity: segIn[1] * (1 - gone),
          transform: `translate(${gap * 10 + segShift(1)}px, ${wobble[1] + fall * 170}px) rotate(${fall * -24}deg)`,
        }}
      >
        {segs[1]}
      </span>
      <span
        style={{
          display: 'inline-block',
          opacity: segIn[2],
          transform: `translate(${gap * 10 + segShift(2)}px, ${wobble[2]}px)`,
        }}
      >
        {segs[2]}
      </span>
      {err && frame >= breakAt + 8 ? (
        <span
          style={{
            marginLeft: 20,
            fontFamily: theme.mono,
            fontSize: 15,
            color: theme.warn,
            padding: '3px 10px',
            borderRadius: 6,
            border: `1.5px solid ${theme.warn}60`,
            background: `${theme.warn}16`,
            opacity: errIn.opacity,
            transform: `${errIn.transform} translateY(-4px)`,
            display: 'inline-block',
            verticalAlign: 'middle',
          }}
        >
          {err}
        </span>
      ) : null}
      {bits.map((b, i) => (
        <span
          key={i}
          style={{
            position: 'absolute',
            left: b.dx,
            top: b.dy,
            width: b.s,
            height: b.s,
            borderRadius: 1,
            background: theme.warn,
            opacity: b.o * 0.9,
            transform: `rotate(${b.o * 40}deg)`,
          }}
        />
      ))}
    </div>
  );
};

/** 下期卡（p5-04「下期视频」词落位浮起；「五大神级武器」词位剪影单独弹出——拆两拍，
 *  剪影与它的词绑定、p5-06 尾不再 3s 静止；措辞只「下期」，剪影零预告） */
const NextCard: React.FC<{at: number; toolAt: number}> = ({at, toolAt}) => {
  const e = useEnter('rise', {at, dur: DUR.f6, dist: 22});
  const bob = useBreathe({period: 110, amp: 3, base: 0, offset: at});
  const tool = useEnter('pop', {at: toolAt, dur: DUR.f5});
  return (
    <div
      style={{
        position: 'absolute',
        left: 1508,
        top: 336,
        opacity: e.opacity,
        transform: `${e.transform} translateY(${bob}px)`,
      }}
    >
      <Panel
        accent={withAlpha(theme.core, 0.5)}
        style={{width: 264, boxSizing: 'border-box', padding: '24px 26px 20px', textAlign: 'center'}}
      >
        <div
          style={{
            fontFamily: theme.serif,
            fontSize: 32,
            fontWeight: 700,
            color: theme.text,
            letterSpacing: 12,
            paddingLeft: 12,
          }}
        >
          {'下期'}
        </div>
        <svg
          width={168}
          height={112}
          viewBox="0 0 168 112"
          style={{marginTop: 14, opacity: tool.opacity, transform: tool.transform}}
        >
          {TOOLBOX_GLYPH(withAlpha(theme.core, 0.92))}
        </svg>
        <div
          style={{
            fontFamily: theme.mono,
            fontSize: 14,
            fontWeight: 700,
            color: theme.tool,
            marginTop: 10,
            opacity: tool.opacity,
            transform: tool.transform,
          }}
        >
          {'5 大专业工具箱'}
        </div>
      </Panel>
    </div>
  );
};

/** 五大神级专业武器定义（下期破晓降临神兵利刃） */
const DIVINE_WEAPONS = [
  {name: 'View', glyph: '👁️', tag: '文件全息透视', color: '#64C4C0'},
  {name: 'Edit', glyph: '⚡', tag: '精确原子替换', color: '#D97757'},
  {name: 'Bash', glyph: '🔨', tag: '终端命令轰鸣', color: '#E6C06A'},
  {name: 'Grep', glyph: '🔍', tag: '全库雷达检索', color: '#7ED321'},
  {name: 'Agent', glyph: '👑', tag: '子智能体集群', color: '#A78BFA'},
];

const BashHand: React.FC<{
  at02: number;
  dur02: number;
  at03: number;
  dur03: number;
  at04: number;
  dur04: number;
}> = ({at02, dur02, at03, dur03, at04, dur04}) => {
  const ringO = useProgress(at02, DUR.f5);
  const frame = useCurrentFrame();

  // 环体伸臂（「回看这双手」）→ 手落位 → bash 家什
  const arm = useDraw(at02 + Math.round(dur02 * 0.22), DUR.f6);
  const hand = useEnter('rise', {at: at02 + Math.round(dur02 * 0.34), dur: DUR.f5, dist: 20});
  const bash = useEnter('pop', {at: at02 + Math.round(dur02 * 0.66), dur: DUR.f5});

  // p5-03（源页原词三串）：拼 cat / 拼 echo / 拼 find
  const strAAt = at03 + Math.round(dur03 * 0.1);
  const strBAt = at03 + Math.round(dur03 * 0.38);
  const strCAt = at03 + Math.round(dur03 * 0.64);
  const breakA = at03 + Math.round(dur03 * 0.86);
  const breakB = breakA + DUR.f3;
  const breakC = breakB + DUR.f3;

  // p5-04：下期神兵利刃破晓降临
  const nextAt = at04 + Math.round(dur04 * 0.12);
  const toolAt = at04 + Math.round(dur04 * 0.65);
  const clusterDim = useDim({at: toolAt, to: 0.35, dur: DUR.f5});

  // 神兵光芒爆发进度
  const divineProgress = useProgress(toolAt, DUR.f6, 'decelerate');
  const divineBeams = useImpulse({at: toolAt, dur: DUR.f6});

  // 灰手生命感
  const handBob = useBreathe({period: 96, amp: 2, base: 0, offset: at02});
  const handShake = useShake({at: breakA, amp: 4, freq: 2.0, decay: true, dur: DUR.f6});

  return (
    <AbsoluteFill>
      {/* 背景破晓金光撕裂深空 */}
      {frame >= toolAt && (
        <div
          style={{
            position: 'absolute',
            inset: 0,
            pointerEvents: 'none',
            zIndex: 15,
            opacity: divineProgress,
          }}
        >
          {/* 金色放射光辉 */}
          <div
            style={{
              position: 'absolute',
              left: '50%',
              top: '50%',
              width: 1400,
              height: 1400,
              marginLeft: -700,
              marginTop: -700,
              background: 'radial-gradient(circle, rgba(230, 192, 106, 0.28) 0%, rgba(217, 119, 87, 0.12) 40%, transparent 70%)',
              transform: `scale(${1 + 0.3 * divineBeams})`,
            }}
          />
        </div>
      )}

      {/* 左簇（环体/臂/手/bash/命令串）：在神兵出世时 dim 让焦 */}
      <div style={{position: 'absolute', inset: 0, opacity: clusterDim}}>
        {/* 环体（M-001 主角侧位，五站缩微、labels 关） */}
        <div style={{position: 'absolute', left: 130, top: 330, opacity: ringO}}>
          <LoopRing size={250} nodes={EMBLEM_NODES} showExit={false} />
        </div>
        {/* 灰臂：自环缘伸向手 */}
        <svg width={340} height={200} viewBox="0 0 340 200" style={{position: 'absolute', left: 316, top: 412, overflow: 'visible'}}>
          <path
            d="M12 44 C 120 8, 230 64, 326 168"
            fill="none"
            stroke={theme.dim}
            strokeWidth={15}
            strokeLinecap="round"
            {...arm}
          />
        </svg>
        {/* 灰手（粗糙原始石器时代感） */}
        <svg
          width={170}
          height={150}
          viewBox="0 0 170 150"
          style={{
            position: 'absolute',
            left: 600,
            top: 545,
            opacity: hand.opacity,
            transform: `${hand.transform} translateY(${handBob}px) translateX(${handShake}px)`,
          }}
        >
          {HAND_GLYPH(theme.dim)}
        </svg>
        {/* 手里仅一把粗糙原始的 bash 铁锤 */}
        <div style={{position: 'absolute', left: 634, top: 460, opacity: bash.opacity, transform: bash.transform}}>
          <Panel accent={withAlpha(theme.tool, 0.75)} style={{padding: '10px 20px'}}>
            <span style={{fontFamily: theme.mono, fontSize: 28, whiteSpace: 'nowrap'}}>
              <span style={{color: theme.core}}>{'$ '}</span>
              <span style={{color: theme.text}}>{'bash 铁锤'}</span>
            </span>
          </Panel>
        </div>
        {/* 三串手拼命令（钻木取火与报错断裂） */}
        <CmdString top={340} at={strAAt} breakAt={breakA} segs={['cat ', 'path/to/', 'file']} wobble={[1, -3, 2]} midX={78} err="cat: no such file" />
        <CmdString top={452} at={strBAt} breakAt={breakB} segs={['echo ', '"..." > ', 'file.py']} wobble={[-2, 3, -1]} midX={128} err='SyntaxError: quotes / escape crash' />
        <CmdString top={564} at={strCAt} breakAt={breakC} segs={['find . ', '-name ', '"*.py"']} wobble={[2, -2, 1]} midX={118} err="find: syntax error" />
      </div>

      {/* 破晓神兵利器阵列（Five Divine Weapons） */}
      {frame >= toolAt && (
        <div
          style={{
            position: 'absolute',
            left: 540,
            top: 360,
            display: 'flex',
            gap: 20,
            zIndex: 25,
            opacity: divineProgress,
            transform: `translateY(${(1 - divineProgress) * 40}px)`,
          }}
        >
          {DIVINE_WEAPONS.map((w, i) => {
            const delay = i * 2;
            const wProg = clamp01((frame - (toolAt + delay)) / 14);
            return (
              <div
                key={w.name}
                style={{
                  width: 160,
                  height: 240,
                  borderRadius: 14,
                  background: 'linear-gradient(180deg, #161D2A 0%, #0D1117 100%)',
                  border: `2px solid ${w.color}`,
                  boxShadow: `0 0 24px ${w.color}50`,
                  display: 'flex',
                  flexDirection: 'column',
                  alignItems: 'center',
                  justifyContent: 'center',
                  gap: 12,
                  padding: 14,
                  textAlign: 'center',
                  transform: `scale(${0.8 + 0.2 * wProg})`,
                  opacity: wProg,
                }}
              >
                <div style={{fontSize: 48, filter: `drop-shadow(0 0 10px ${w.color})`}}>{w.glyph}</div>
                <div style={{fontFamily: theme.mono, fontSize: 24, fontWeight: 700, color: w.color}}>
                  {w.name}
                </div>
                <div style={{fontFamily: theme.sans, fontSize: 13, color: theme.dim, lineHeight: 1.3}}>
                  {w.tag}
                </div>
              </div>
            );
          })}
        </div>
      )}

      <NextCard at={nextAt} toolAt={toolAt} />
    </AbsoluteFill>
  );
};

// ── 5-C 片尾署源卡（尾部署源位，RSI I-080 豁免） ────────────────────────

const CreditCard: React.FC<{at07: number; dur07: number}> = ({at07, dur07}) => {
  // 卡随 p5-05 口播同拍淡入；两行先后落定（课程名约 56% 被念到，次行隔 DUR.f6 跟落）；
  // 自右 70px 微引归位（5-B→5-C 焦点位移 ≈1/3 屏宽，给眼睛一条回扫动线）
  const card = useEnter('rise', {at: at07 + 2, dur: DUR.f6, dist: 24, restBottom: 560});
  const lead = useProgress(at07 + 2, DUR.f6);
  const l1At = at07 + Math.round(dur07 * 0.56);
  const l1 = useProgress(l1At, DUR.f5);
  const l2At = l1At + DUR.f6;
  const l2 = useProgress(l2At, DUR.f5);
  const mit = useProgress(l2At + 8, DUR.f4);
  return (
    <div
      style={{
        position: 'absolute',
        inset: 0,
        display: 'flex',
        justifyContent: 'center',
        alignItems: 'flex-start',
        paddingTop: 316,
        opacity: card.opacity,
        transform: `${card.transform} translateX(${(1 - lead) * 70}px)`,
      }}
    >
      <Panel
        accent={withAlpha(theme.core, 0.4)}
        style={{position: 'relative', padding: '46px 64px', textAlign: 'center'}}
      >
        <div
          style={{
            fontFamily: theme.serif,
            fontSize: 56,
            fontWeight: 700,
            color: theme.text,
            letterSpacing: 2,
            whiteSpace: 'nowrap',
            opacity: l1,
            transform: `translateY(${(1 - l1) * 12}px)`,
          }}
        >
          {'Learn Claude Code'}
        </div>
        <div
          style={{
            fontFamily: theme.mono,
            fontSize: 28,
            color: theme.dim,
            marginTop: 20,
            whiteSpace: 'nowrap',
            opacity: l2,
            transform: `translateY(${(1 - l2) * 10}px)`,
          }}
        >
          {'github.com/shareAI-lab/learn-claude-code'}
        </div>
        {/* 角注（卡面第 3 行信息，≤3 行封顶） */}
        <div
          style={{
            position: 'absolute',
            top: 16,
            right: 20,
            fontFamily: theme.mono,
            fontSize: 16,
            color: theme.dim,
            letterSpacing: 1,
            opacity: mit * 0.9,
          }}
        >
          {'MIT'}
        </div>
      </Panel>
    </div>
  );
};

/** 幕末渐黑（红线四）：挂在 5-C Sequence 最后子节点，盖过署源卡；
 *  useFadeOut 在本 Sequence 语境取 5-C 局部帧，窗=末 beat 总时长
 *  （p5-05..p5-06 之和）——终点即本幕终点，勿改用末句单句窗。 */
const FadeTail: React.FC<{span: number}> = ({span}) => {
  const keep = useFadeOut(span, {frames: 36});
  return <AbsoluteFill style={{background: '#000', opacity: 1 - keep, pointerEvents: 'none'}} />;
};

// ── 幕组装 ──────────────────────────────────────────────────────────────

export const P5CoreAndRim: React.FC<{scene: SceneRange}> = ({scene}) => {
  const w = (fromId: string, toId?: string) => beatWindow(scene.sentences, scene.from, fromId, toId);
  const at = (id: string) => w(id).from;
  const dur = (id: string) => w(id).durationInFrames;

  // 镜界（narration 幕内 3 beat，联缀覆盖本幕全部句）
  const bA = w('p5-01');
  const bB = w('p5-02', 'p5-04');
  const bC = w('p5-05', 'p5-06');

  return (
    <AbsoluteFill>
      <Sequence {...bA} name="5-A">
        <QuoteShot at01={at('p5-01') - bA.from} dur01={dur('p5-01')} />
      </Sequence>
      <Sequence {...bB} name="5-B">
        <BashHand
          at02={at('p5-02') - bB.from}
          dur02={dur('p5-02')}
          at03={at('p5-03') - bB.from}
          dur03={dur('p5-03')}
          at04={at('p5-04') - bB.from}
          dur04={dur('p5-04')}
        />
      </Sequence>
      <Sequence {...bC} name="5-C">
        <CreditCard at07={at('p5-05') - bC.from} dur07={dur('p5-05')} />
        {/* 幕末渐黑：最后子节点，盖过署源卡（全片最后画面在此收束） */}
        <FadeTail span={bC.durationInFrames} />
      </Sequence>
    </AbsoluteFill>
  );
};

export default P5CoreAndRim;
