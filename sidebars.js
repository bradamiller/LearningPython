// @ts-check

/**
 * Curriculum sidebar. Mirrors the module/lesson folder structure.
 * Modules 1-5 are real pages. Module 6 (optional) has an overview page; its
 * lessons arrive as the source curriculum's Module 6 is written.
 * Add a new lesson's doc id here under its module category.
 *
 * @type {import('@docusaurus/plugin-content-docs').SidebarsConfig}
 */
const sidebars = {
  curriculumSidebar: [
    'how-this-course-works',
    'templates',
    {
      type: 'category',
      label: 'Module 1 · Learning to Drive',
      collapsed: true,
      items: [
        'module-01-driving/lesson-00-what-is-a-robot',
        'module-01-driving/lesson-01-meet-the-xrp',
        'module-01-driving/lesson-02-drawing-shapes',
        'module-01-driving/lesson-03-introduction-to-functions',
        'module-01-driving/lesson-04-parameters-and-customization',
        'module-01-driving/lesson-05-polygon-function',
        'module-01-driving/lesson-06-differential-drive',
        'module-01-driving/lesson-07-blockly-challenges',
        'module-01-driving/lesson-08-hello-python',
        'module-01-driving/lesson-09-variables-and-expressions',
        'module-01-driving/lesson-10-python-loops',
        'module-01-driving/lesson-11-python-functions',
        'module-01-driving/lesson-12-python-final-project',
      ],
    },
    {
      type: 'category',
      label: 'Module 2 · Line Tracking',
      collapsed: true,
      items: [
        'module-02-line-tracking/lesson-00-overview',
        'module-02-line-tracking/lesson-01-reflectance-sensor',
        'module-02-line-tracking/lesson-02-drive-to-the-edge',
        'module-02-line-tracking/lesson-03-bounce-driving',
        'module-02-line-tracking/lesson-04-random-turns',
        'module-02-line-tracking/lesson-05-proportional-control',
        'module-02-line-tracking/lesson-06-two-sensor-following',
        'module-02-line-tracking/lesson-07-sensor-functions',
        'module-02-line-tracking/lesson-08-detecting-intersections',
        'module-02-line-tracking/lesson-09-line-tracking-functions',
        'module-02-line-tracking/lesson-10-final-project',
      ],
    },
    {
      type: 'category',
      label: 'Module 3 · Grid Driving',
      collapsed: true,
      items: [
        'module-03-grid-driving/lesson-00-overview',
        'module-03-grid-driving/lesson-01-introduction-to-the-grid',
        'module-03-grid-driving/lesson-02-driving-multiple-intersections',
        'module-03-grid-driving/lesson-03-turning-on-the-grid',
        'module-03-grid-driving/lesson-04-final-project',
      ],
    },
    {
      type: 'category',
      label: 'Module 4 · Manhattan Navigation',
      collapsed: true,
      items: [
        'module-04-manhattan/lesson-00-overview',
        'module-04-manhattan/lesson-01-the-main-program',
        'module-04-manhattan/lesson-02-a-path-that-grows',
        'module-04-manhattan/lesson-03-the-planner-every-direction',
        'module-04-manhattan/lesson-04-the-driver',
        'module-04-manhattan/lesson-05-turning',
        'module-04-manhattan/lesson-06-on-the-robot',
      ],
    },
    {
      type: 'category',
      label: 'Module 5 · Pathfinding Around Obstacles',
      collapsed: true,
      items: [
        'module-05-pathfinding/lesson-00-overview',
        'module-05-pathfinding/lesson-01-finding-the-path-by-hand',
        'module-05-pathfinding/lesson-02-numbers-and-neighbors',
        'module-05-pathfinding/lesson-03-compute-bfs-path',
        'module-05-pathfinding/lesson-04-testing-and-swapping',
        'module-05-pathfinding/lesson-05-obstacle-detection',
        'module-05-pathfinding/lesson-06-building-experience',
        'module-05-pathfinding/lesson-07-capstone-project',
      ],
    },
    {
      type: 'category',
      label: "Module 6 · Dijkstra's Algorithm (optional)",
      collapsed: true,
      items: [
        'module-06-dijkstra/lesson-00-overview',
        'module-06-dijkstra/lesson-01-fewest-steps-isnt-fastest',
        'module-06-dijkstra/lesson-02-weights-in-the-graph',
        'module-06-dijkstra/lesson-03-from-bfs-to-dijkstra',
        'module-06-dijkstra/lesson-04-drive-it',
        'module-06-dijkstra/lesson-05-three-planners-one-harness',
      ],
    },
  ],

  // The alternate Module 5 (docs/experimental/module-05-alt/): a copy of Module 5
  // for trying other ways of presenting BFS. Its own sidebar, linked from no
  // navbar item, so students never land on it from the lesson list.
  experimentalSidebar: [
    {
      type: 'category',
      label: 'Module 5 (Alternate) · experimental',
      collapsed: false,
      items: [
        'experimental/module-05-alt/lesson-00-overview',
        'experimental/module-05-alt/lesson-01-finding-the-path-by-hand',
        'experimental/module-05-alt/lesson-02-numbers-and-neighbors',
        'experimental/module-05-alt/lesson-03-compute-bfs-path',
        'experimental/module-05-alt/lesson-04-testing-and-swapping',
        'experimental/module-05-alt/lesson-05-obstacle-detection',
        'experimental/module-05-alt/lesson-06-building-experience',
        'experimental/module-05-alt/lesson-07-capstone-project',
      ],
    },
  ],

  // The teacher guide (docs/teacher-guide/): planning, setup, assessment and
  // design notes that belong to no one lesson. Its own sidebar, reached from the
  // "Teacher Guide" navbar item, so it doesn't sit in the students' lesson list.
  teacherGuideSidebar: [
    'teacher-guide/index',
    'teacher-guide/setting-up',
    'teacher-guide/planning',
    'teacher-guide/python-skills',
    'teacher-guide/assessment',
    'teacher-guide/differentiation',
    'teacher-guide/course-design',
    {
      type: 'category',
      label: 'Sample programs',
      link: {type: 'doc', id: 'teacher-guide/sample-programs/index'},
      collapsed: false,
      items: [
        'teacher-guide/sample-programs/module-1',
        'teacher-guide/sample-programs/module-2',
        'teacher-guide/sample-programs/module-3',
        'teacher-guide/sample-programs/module-4',
        'teacher-guide/sample-programs/module-5',
        'teacher-guide/sample-programs/module-6',
      ],
    },
  ],
};

export default sidebars;
