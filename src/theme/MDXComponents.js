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
import {PlanSim, PlannerSim, HeadingSim, DeliverySim} from '@site/src/components/GridSims';
import {WalkSim, NumberSim, WaveSim, StepSim, NeighborsSim, PathCheckSim} from '@site/src/components/WaveSims';
import {DetectSim} from '@site/src/components/ObstacleSims';
import {RaceSim, CostSim} from '@site/src/components/CostSims';
import ShapeSim from '@site/src/components/ShapeSims';
import {EncoderSim, WheelRollSim, StraightSim} from '@site/src/components/EncoderSims';
import {GyroHeadingSim} from '@site/src/components/GyroSims';
import {DriveSim, CircleSim} from '@site/src/components/DriveSims';
import {CodeRunSim} from '@site/src/components/CodeRunSims';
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
  PlanSim,
  PlannerSim,
  HeadingSim,
  DeliverySim,
  WalkSim,
  NumberSim,
  WaveSim,
  StepSim,
  NeighborsSim,
  PathCheckSim,
  DetectSim,
  RaceSim,
  CostSim,
  ShapeSim,
  EncoderSim,
  WheelRollSim,
  StraightSim,
  GyroHeadingSim,
  DriveSim,
  CircleSim,
  CodeRunSim,
  OptionalExtension,
  SideBySide,
  LessonHeader,
  Objectives,
  TeacherBanner,
  CardGrid,
  InfoCard,
  Decide,
};
