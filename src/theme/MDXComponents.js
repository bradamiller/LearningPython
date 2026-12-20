import MDXComponents from '@theme-original/MDXComponents';
import TeacherNote from '@site/src/components/TeacherNote';
import KnowledgeCheck from '@site/src/components/KnowledgeCheck';
import {Video, Figure, PlayFigure, TreeFigure, StepFigure, AppLink} from '@site/src/components/Media';
import {Block, BlockProgram, BlockShot} from '@site/src/components/Blocks';
import {QuizSheet, QuizLink, QuizIndex} from '@site/src/components/Quiz';
import Reveal from '@site/src/components/Reveal';
import Callout from '@site/src/components/Callout';
import Todo from '@site/src/components/Todo';
import {LineErrorSim, LineFollowSim, LineReadingSim} from '@site/src/components/LineFollowSims';
import {RandomBounceSim, RangefinderSim} from '@site/src/components/SensorSims';
import TurnToSim from '@site/src/components/TurnSims';
import ShapeSim from '@site/src/components/ShapeSims';
import WallStopSim from '@site/src/components/WallStopSim';
import {EncoderSim, WheelRollSim, StraightSim} from '@site/src/components/EncoderSims';
import {GyroHeadingSim} from '@site/src/components/GyroSims';
import OptionalExtension, {SideBySide} from '@site/src/components/OptionalExtension';
import {
  LessonHeader,
  Objectives,
  TeacherBanner,
  CardGrid,
  InfoCard,
  Decide,
} from '@site/src/components/Lesson';

// Register curriculum components globally so lesson .mdx files can use them
// as plain tags — no per-file import lines.
export default {
  ...MDXComponents,
  TeacherNote,
  KnowledgeCheck,
  Video,
  Figure,
  PlayFigure,
  TreeFigure,
  StepFigure,
  AppLink,
  Block,
  BlockProgram,
  BlockShot,
  QuizSheet,
  QuizLink,
  QuizIndex,
  Reveal,
  Callout,
  Todo,
  LineErrorSim,
  LineReadingSim,
  RandomBounceSim,
  RangefinderSim,
  LineFollowSim,
  TurnToSim,
  ShapeSim,
  WallStopSim,
  EncoderSim,
  WheelRollSim,
  StraightSim,
  GyroHeadingSim,
  OptionalExtension,
  SideBySide,
  LessonHeader,
  Objectives,
  TeacherBanner,
  CardGrid,
  InfoCard,
  Decide,
};
