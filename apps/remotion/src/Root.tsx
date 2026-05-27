import {CalculateMetadataFunction, Composition, Folder} from 'remotion';
import {
  StoryVideo,
  storyVideoDefaultProps,
  StoryVideoProps,
  StoryVideoSchema,
} from './compositions/StoryVideo';

const FPS = 30;

const calculateStoryMetadata: CalculateMetadataFunction<StoryVideoProps> = async ({props}) => {
  const seconds = props.lines.reduce((total, line) => total + (line.duration_seconds ?? 3), 0);
  return {
    durationInFrames: Math.max(1, Math.ceil(seconds * (props.fps ?? FPS))),
    fps: props.fps ?? FPS,
    width: props.width ?? 1920,
    height: props.height ?? 1080,
    props,
  };
};

export const RemotionRoot = () => {
  return (
    <Folder name="Templates">
      <Composition
        id="StoryVideo"
        component={StoryVideo}
        durationInFrames={300}
        fps={FPS}
        width={1920}
        height={1080}
        defaultProps={storyVideoDefaultProps}
        schema={StoryVideoSchema}
        calculateMetadata={calculateStoryMetadata}
      />
    </Folder>
  );
};
