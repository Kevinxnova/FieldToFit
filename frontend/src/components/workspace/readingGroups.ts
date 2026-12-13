import { readingSections, type ReadingSectionName } from './readingSections';

type Label = [string, string];
export type ReadingGroup = {
  title: Label;
  items: {anchor: string; title: Label; path: string; short?: Label}[];
};

function section(name: ReadingSectionName, short?: Label) {
  return { ...readingSections[name], short };
}

// Item order is also the order of the section previews on the home page.
export const readingGroups: ReadingGroup[] = [
  {
    title: ['今日动态', 'Today'],
    items: [
      {anchor: 'daily-preview', title: ['AI 日报', 'AI Daily'], short: ['AI 日报', 'AI Daily'], path: '/for-you/daily'},
      section('news', ['近期动态', 'News']),
      section('hot-cards'),
    ],
  },
  {
    title: ['深入理解', 'In depth'],
    items: [
      {anchor: 'technical-evolution-maps', title: ['技术报告精选&分析', 'Selected Technical Reports & Analysis'], short: ['技术报告', 'Reports'], path: '/maps'},
      section('ai-science', ['AI 科学研究', 'Research']),
      {anchor: 'llm-evolution', title: ['大模型技术演进', 'LLM technical evolution'], path: '/for-you/evolution'},
    ],
  },
  {
    title: ['持续关注', 'Following'],
    items: [
      section('openai'), section('anthropic'),
      section('models', ['模型图表', 'Charts']),
      section('watch', ['对象档案', 'Profiles']),
    ],
  },
  {
    title: ['历史与探索', 'Explore'],
    items: [
      {...section('codex'), title: ['历史专题', 'Historical topics'], short: ['Codex 日志', 'Codex log']},
      {anchor: 'developer-projects', title: ['开发者投稿项目', 'Developer projects'], short: ['社区投稿', 'Community'], path: '/community#developer-projects'},
    ],
  },
];
