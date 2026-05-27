import {zColor} from '@remotion/zod-types';
import React from 'react';
import {
  AbsoluteFill,
  interpolate,
  spring,
  useCurrentFrame,
  useVideoConfig,
} from 'remotion';
import {z} from 'zod';

const LineSchema = z.object({
  id: z.string(),
  text: z.string(),
  voice: z.string().default('default'),
  visual: z.string().nullable().optional(),
  duration_seconds: z.number().positive().nullable().optional(),
});

export const StoryVideoSchema = z.object({
  title: z.string(),
  lines: z.array(LineSchema),
  width: z.number().optional(),
  height: z.number().optional(),
  fps: z.number().optional(),
  accentColor: zColor().default('#ff5a3d'),
  backgroundColor: zColor().default('#f7f2e8'),
});

export type StoryVideoProps = z.infer<typeof StoryVideoSchema>;

export const storyVideoDefaultProps: StoryVideoProps = {
  title: 'English Practice - Apple',
  width: 1920,
  height: 1080,
  fps: 30,
  accentColor: '#ff5a3d',
  backgroundColor: '#f7f2e8',
  lines: [
    {
      id: 'intro',
      text: 'Hi! Today we are learning the word apple.',
      voice: 'default',
      visual: 'A bright red apple on a table.',
      duration_seconds: 3.5,
    },
    {
      id: 'repeat',
      text: 'Apple. Can you say apple?',
      voice: 'default',
      visual: 'The word apple appears beside the fruit.',
      duration_seconds: 3,
    },
    {
      id: 'sentence',
      text: 'I eat an apple. Great job!',
      voice: 'default',
      visual: 'A simple sentence appears with a cheerful check mark.',
      duration_seconds: 3.5,
    },
  ],
};

type TimedLine = StoryVideoProps['lines'][number] & {
  startFrame: number;
  endFrame: number;
};

const getTimedLines = (lines: StoryVideoProps['lines'], fps: number): TimedLine[] => {
  let cursor = 0;
  return lines.map((line) => {
    const durationFrames = Math.max(1, Math.round((line.duration_seconds ?? 3) * fps));
    const timedLine = {
      ...line,
      startFrame: cursor,
      endFrame: cursor + durationFrames,
    };
    cursor += durationFrames;
    return timedLine;
  });
};

export const StoryVideo: React.FC<StoryVideoProps> = ({
  title,
  lines,
  accentColor = '#ff5a3d',
  backgroundColor = '#f7f2e8',
}) => {
  const frame = useCurrentFrame();
  const {fps, durationInFrames} = useVideoConfig();
  const timedLines = getTimedLines(lines, fps);
  const activeLine =
    timedLines.find((line) => frame >= line.startFrame && frame < line.endFrame) ??
    timedLines[timedLines.length - 1];
  const activeIndex = Math.max(0, timedLines.findIndex((line) => line.id === activeLine?.id));
  const localFrame = activeLine ? frame - activeLine.startFrame : frame;

  const enter = spring({
    frame: localFrame,
    fps,
    config: {damping: 18, stiffness: 120},
  });
  const wordScale = interpolate(enter, [0, 1], [0.94, 1]);
  const progress = interpolate(frame, [0, durationInFrames - 1], [0, 100], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });

  return (
    <AbsoluteFill className="story-root" style={{backgroundColor}}>
      <div className="story-progress" style={{width: `${progress}%`, backgroundColor: accentColor}} />
      <div className="story-frame">
        <header className="story-header">
          <span className="story-kicker">GenAI Media Lab</span>
          <h1>{title}</h1>
        </header>

        <main className="story-main">
          <section className="story-word-panel" style={{transform: `scale(${wordScale})`}}>
            <div className="story-apple" aria-hidden="true">
              <div className="story-leaf" />
            </div>
            <p>{activeLine?.text}</p>
          </section>

          <aside className="story-visual-note">
            <span>{String(activeIndex + 1).padStart(2, '0')}</span>
            <p>{activeLine?.visual ?? 'Visual prompt pending'}</p>
          </aside>
        </main>

        <footer className="story-timeline">
          {timedLines.map((line, index) => (
            <div
              className={index === activeIndex ? 'story-dot story-dot-active' : 'story-dot'}
              key={line.id}
              style={{borderColor: index === activeIndex ? accentColor : undefined}}
            />
          ))}
        </footer>
      </div>
    </AbsoluteFill>
  );
};
