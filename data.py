# Static survey definitions and course data for FutureYOU IQ.

COURSES = [
    {
        'code': 'po_honours',
        'name': 'Bachelor of Prosthetics and Orthotics (Honours)',
        'subjects': [
            ('SPE1CBM', 'Clinical Biomechanics of Movement', 1),
            ('POR1COF', 'Clinical Orthotics 1', 1),
            ('HLT1FPC', 'Foundations of Professional Communications', 1),
            ('HBS1HBA', 'Human Biosciences A', 1),
            ('HBS1HBB', 'Human Biosciences B', 1),
            ('POR1SUM', 'Prosthetics and Orthotics Clinical Tools and Manufacturing Technologies', 1),
            ('HLT1RAE', 'Research and Evidence in Practice', 1),
            ('PHE1UHW', 'Understanding Health and Wellbeing', 1),
            ('POR2SLF', 'Acute Clinical Management in Prosthetics and Orthotics', 2),
            ('HBS2ALT', 'Anatomy of the lower limb and trunk', 2),
            ('POR2ATD', 'Assistive Technology and User Centred Design', 2),
            ('POR2CAT', 'Clinical Assessment Techniques', 2),
            ('POR2EOF', 'Clinical Orthotics 2', 2),
            ('HBS3001', 'Human Pathophysiology', 2),
            ('HLT2IEP', 'Integrating Evidence into Practice', 2),
            ('POR2MUL', 'Introduction to Prosthetic Management', 2),
            ('POR3ELP', 'Advanced Prosthetic Management', 3),
            ('POR3ACR', 'Applied Clinical Research in Prosthetics and Orthotics', 3),
            ('POR3CFA', 'Clinical Orthotic Management', 3),
            ('POR3CTT', 'Clinical Transtibial Prosthetics', 3),
            ('POR3EFA', 'Evidence for Orthotic Management', 3),
            ('POR3ETT', 'Evidence of Transtibial Prosthetics', 3),
            ('POR3PGD', 'Global Perspective on Disability and Prosthetics and Orthotics', 3),
            ('HLT4PPP', 'Project Planning and Preparation', 4),
            ('HLT4RPP', 'Research Project Planning', 4),
            ('POR4CTP', 'Clinical Thinking and Practice', 4),
            ('HLT4HIP', 'Honours Industry Project', 4),
            ('HLT4HRP', 'Honours Research Project', 4),
            ('POR4PCS', 'Prosthetic and Orthotic Clinical Skills', 4),
            ('POR4CEA', 'Clinical Education in Prosthetics and Orthotics A', 4),
            ('POR4ECE', 'Extended Clinical Education', 4),
        ],
    }
]

YEAR_OPTIONS = ['1', '2', '3', '4', '5', 'Other']
FORM_STATUS_OPTIONS = [('0', 'Incomplete'), ('1', 'Unverified'), ('2', 'Complete')]

DOMAINS = [
    'Arts, social sciences and communications',
    'Business and commerce',
    'Criminology',
    'Education and teaching',
    'Engineering',
    'Health',
    'Information technology',
    'Law',
    'Science',
]
LIKERT_OPTIONS = [('1', 'Strongly Disagree'), ('2', 'Disagree'), ('3', 'Slightly Agree'), ('4', 'Agree'), ('5', 'Strongly Agree')]

SUBJECT_MAPPING_INTRO = """The purpose of the following subject mapping survey is to benchmark higher education/tertiary institution course discipline subjects/units with the three Graduate Employability Cycle of Learning (Grant, Hanlon & Young, 2024) Phases to align industry and self-awareness factors, experiential learning, and [employability] signal indicators to determine, where, throughout a course discipline, students are involved in employability development.

The survey is divided into four subject mapping templates:
1. Pre-Condition Phase 1 - Industry Awareness factors
2. Pre-Condition Phase 1 - Self-Awareness factors
3. Practical Experiences
4. Observed Signal Phase 3 - Indicators

The subject mapping survey seeks to recognise and capture all course discipline activity that contributes to developing student employability, no matter how small. In doing so, the aim is to recognise the extent of activity that contributes to the development of graduate employability in a course discipline that is implemented across all discipline subjects (and year levels).

*Please refer to the Graduate Employability Cycle of Learning Implementation Guide for an in-depth outline or further information."""

INDUSTRY_AWARENESS = [
    {
        'key': 'job_classifications1',
        'title': 'Industry Awareness Factor 1',
        'name': 'Job Classifications',
        'description': 'A system for objectively and accurately defining and evaluating the duties, responsibilities, tasks, and authority level of a job. The job classification is a thorough description of the job responsibilities of a position without regard to the knowledge, skills, experience, and education of the individuals currently performing the job.',
        'question': 'Question - In this subject, are there class discussions, tools or resources that are used to recognise job classifications in the course discipline?',
        'hint': '*The drop-down menu provides suggestions relating to how job classifications could be shared, discussed, explored or viewed within the subject. Please select all responses that apply.',
        'options': ['Class discussions', 'Job descriptions', 'Job search sites', 'Industry organisation websites', 'Job skills reports', 'Market research reports', 'Business reports', 'Industry research report', 'Industry governing body website', 'Links or guidance to resources', 'Other (Please specify)']
    },
    {
        'key': 'advertised_employment2',
        'title': 'Industry Awareness Factor 2',
        'name': 'Advertised Employment',
        'description': 'Job opportunities advertised in specific industry with particular attention to the industry terminology, expected duties, industry standards, and working environment.',
        'question': 'Question - Is access to advertised employment available in the subject?',
        'hint': '*The drop-down menu provides suggestions relating to how advertised employment could be shared, discussed, explored or viewed within the subject. Please select all responses that apply.',
        'options': ['Class discussions', 'University jobs board', 'Industry placement opportunities', 'Links to job search sites (paid)', 'Links to voluntary industry opportunities', 'Other']
    },
    {
        'key': 'struct_industry_sec3',
        'title': 'Industry Awareness Factor 3',
        'name': 'Structure of Industry Sector',
        'description': 'Industry job roles are undertaken in a range of workplace settings influenced by the services provided, facilities available, and the target groups which typify the structure of the corresponding industry sector.',
        'question': 'Question - In this subject, is the structure of the industry discipline evident from class discussion, tools or resources that are provided?',
        'hint': '*The drop-down menu provides suggestions relating to how the structure of the industry discipline are shared, discussed, explored or viewed within the subject. Please select all responses that apply.',
        'options': ['Class discussion', 'Excursions to workplaces', 'Guest speaker', 'Industry event', 'Collection of demographic data', 'Class presentation', 'Industry profile assessment', 'Industry placement report', 'Other']
    },
    {
        'key': 'interrelated_industries4',
        'title': 'Industry Awareness Factor 4',
        'name': 'Interrelated Industries',
        'description': "Refers to multiple industries in which transferable skills are applicable across industry jobs due to the similarity of the skills employers' demand. This awareness factor is based on the notion that transferability of these capabilities occurs in different contexts which complements previous studies.",
        'question': 'Question - In this subject, is the identification of interrelated industries and their connections to the subject discipline evident?',
        'hint': '*The drop-down menu provides suggestions relating to how interrelated industries could be shared, discussed, explored or viewed within the subject. Please select all responses that apply.',
        'options': ['Class discussions', 'Pathway profiling', 'Guest speakers', 'Job skills sites', 'Pathways indicator', 'Informational interviews', 'Industry reports', 'Postgraduate study seminars', 'Postgraduate study information links', 'Other']
    },
    {
        'key': 'training_requirements5',
        'title': 'Industry Awareness Factor 5',
        'name': 'Additional requirements and training',
        'description': 'The type of requirements and workplace training employers seek from a graduate in addition to their undergraduate degree, e.g. Technical licences; Working with Children Check; CPR and First Aid.',
        'question': 'Question - Are additional requirements and training information or opportunities provided/made accessible through this subject?',
        'hint': '*The drop-down menu provides suggestions relating to how additional training requirements and training could be shared, discussed, explored or viewed within the subject. Please select all responses that apply.',
        'options': ['Class discussion', 'First Aid/CPR', 'Working with Children Check/Similar', 'Industry/technical license', 'Other']
    },
    {
        'key': 'jobstatus_salary6',
        'title': 'Industry Awareness Factor 6',
        'name': 'Job Status and Salary',
        'description': 'Job status refers to the type of employment arrangement e.g. full time, casual. Salary refers to a nominated amount of money/earning associated with an advertised position.',
        'question': 'Question - In this subject, are both job status and salary of the given industry discipline explored?',
        'hint': '*The drop-down menu provides suggestions relating to how job status and salary could be discussed, explored or viewed within the subject. Please select all responses that apply.',
        'options': ['Class discussion', 'Links to job searches', 'Salary finders', 'External industry profiles', 'Job descriptions', 'Assessment e.g. informational interview', 'Other']
    },
]

SELF_AWARENESS = [
    {
        'key': 'degree_skills_application1',
        'title': 'Self Awareness Factor 1',
        'name': 'Degree knowledge, skills and application',
        'description': "The theory and knowledge gained from a degree that can be applied in a practical setting to heighten a pre-qualified student's understanding of the operations, skills and knowledge required an associated industry organisation.",
        'question': 'Question - Does the subject provide an opportunity for students to connect or apply their knowledge and skills to the discipline?',
        'hint': '*The following list provides an indication of the types of activity that may be associated with degree knowledge, skills and application that could be shared, discussed, explored or viewed. Please select all responses that apply.',
        'options': ['Class discussion', 'Links to University/tertiary Graduate Capabilities', 'Portfolio development', 'Self-awareness activities/assessment', 'Explorations of self, activities e.g. card sorts', 'Other (Please specify)']
    },
    {
        'key': 'career_dev_learning2',
        'title': 'Self Awareness Factor 2',
        'name': 'Career development learning',
        'description': "Having the capacity to learn about self/the individual and work/industry to recognise the development of the skills and attributes necessary to navigate and manage a successful and satisfying career throughout one's career lifespan.",
        'question': 'Question - Does this subject provide opportunities to identify and strengthen career development learning?',
        'hint': '*The following list provides an indication of the types of activity that may be associated with career development learning that could be shared, discussed, explored or viewed. Please select all responses that apply.',
        'options': ['Class discussion', 'Career development learning modules', 'Goal setting activities', 'Identification of skills, strengths, values, personality activities', 'Personal branding portfolio', 'Postgraduate study seminars', 'Postgraduate study information links', 'Other (Please specify)']
    },
    {
        'key': 'emotional_intelligence3',
        'title': 'Self Awareness Factor 3',
        'name': 'Emotional intelligence',
        'description': "A type of social intelligence whereby an ability to monitor and regulate one's own and understand others' emotions to guide thinking and actions. In addition, the process of learning involves the various emotions experienced by pre-qualified students when undertaking tests, examinations, homework and to meeting deadlines.",
        'question': 'Question - Does this subject provide opportunities or activities related to developing or strengthening emotional intelligence capabilities?',
        'hint': '*The following list provides an indication of the types of activity that may be associated with emotional intelligence that could be shared, discussed, explored or viewed. Please select all responses that apply.',
        'options': ['Class discussion', 'Leadership recognition e.g. awards', 'Project management', 'Group project work', 'Reflective tasks', 'Other (Please specify)']
    },
    {
        'key': 'reflect_assess_evaluate4',
        'title': 'Self Awareness Factor 4',
        'name': 'Reflect, assess and evaluate',
        'description': "Learning from lived experiences and applying improvements are products of reflection, assessment, and evaluation. This awareness factor focuses on a pre-qualified student's ability to reflect, assess and evaluate while undertaking practical experience to develop a social awareness of the organisational context in relation to their capabilities and making informed career choices.",
        'question': 'Question - Does this subject provide activity relating to self-reflection, self-assessment or self-evaluation?',
        'hint': '*The following list provides an indication of the types of activity that may be associated with reflecting, assessing and evaluating that could be shared, discussed, explored or viewed. Please select all responses that apply.',
        'options': ['Class discussion', 'Industry observation reports', 'Skills and strengths assessment', 'Competency evaluations', 'Values assessment', 'Goal reflections', 'Reflection journal', 'Other']
    },
]

PRACTICAL_EXPERIENCE = [
    {
        'key': 'concrete_experience1',
        'title': 'Stage 1 - Experiential Learning Cycle',
        'name': 'Concrete Experience',
        'description': 'Engagement in a new practical experience.',
        'question': 'Question - Does this subject provide opportunities for students to engage in practical experiences? (Yes 1 environment other than the workplace; Yes 2 in the workplace.)',
        'hint': '*The following list provides an indication of the types of activity that may be associated with having concrete experience that could be shared, discussed, explored or viewed. Please select all responses that apply.',
        'options': ['Simulated experiences', 'Related workplace employment (paid)', 'Related work (voluntary)', 'Case studies', 'Class projects directly with an organisation', 'Other (Please specify)']
    },
    {
        'key': 'reflective_observation2',
        'title': 'Stage 2 - Experiential Learning Cycle',
        'name': 'Reflective Observation',
        'description': 'Observe, reflect, and make sense of the experience.',
        'question': 'Question - Does this subject offer opportunities to observe, reflect and make sense of an experience?',
        'hint': '*The following list provides an indication of the types of activity that may be associated with Reflective Observation that could be shared, discussed, explored or viewed. Please select all responses that apply.',
        'options': ['Report: Industry placement/experience', 'Journal Reflection', 'Logbook descriptions', 'Career Portfolio', 'Other (Please specify)']
    },
    {
        'key': 'abstract_concept3',
        'title': 'Stage 3 - Experiential Learning Cycle',
        'name': 'Abstract Conceptualisation',
        'description': 'Create ideas and integrate learning.',
        'question': 'Question - Does this subject offer students an opportunity to create ideas and integrate learning into the subject from having had a related practical experience?',
        'hint': '*The following list provides an indication of the types of activity that may be associated with abstract conceptualisation that could be shared, discussed, explored or viewed. Please select all responses that apply.',
        'options': ['Industry-based projects', 'Development of Business plans', 'Action tasks planning', 'Problem-solving projects', 'Other (Please specify)']
    },
    {
        'key': 'active_experimentation4',
        'title': 'Stage 4 - Experiential Learning Cycle',
        'name': 'Active Experimentation',
        'description': 'Adopt problem-solving and decision-making to test new ideas.',
        'question': 'Question - Does this subject offer students an opportunity to adopt problem-solving and decision-making to test new ideas as a result of having a practical experience?',
        'hint': '*The following list provides an indication of the types of activity that may be associated with Active Experimentation that could be shared, discussed, explored or viewed. Please select all responses that apply.',
        'options': ['Workplace based problem solving projects', 'Practical experience report', 'Practical experience outcomes/recommendations', 'Adaptation to classroom assessment', 'Other (Please specify)']
    },
]

OBSERVED_SIGNALS = [
    {
        'key': 'obs_signal_indicator1',
        'title': 'Observed Signals Indicator 1',
        'name': 'Experienced industry referees',
        'description': 'Reputable industry employers are selective when acting as a referee; through experience these referees can recognise hard-working practicum students.',
        'question': 'Question - In this subject, are industry referees identified, and their roles explored?',
        'hint': '*The drop-down menu provides suggestions relating to how experienced industry referees could be identified, explored or viewed within the subject. Please select all responses that apply.',
        'options': ['Class discussion', 'Practical experience opportunities [potential referee exposure]', 'Identification of suitable supervisors/mentors [placements/projects]', 'Supervisor feedback surveys', 'Competence assessments [projects & placements]', 'Industry network events', 'Placement visits [feedback]', 'Industry placement supervision guidelines', 'Other (Please specify)']
    },
    {
        'key': 'referee_check2',
        'title': 'Observed Signals Indicator 2',
        'name': 'Referee check: Alignment of applicant and referee',
        'description': 'Direct observation by referees of interpersonal communication, and critical thinking; occurring over a period; in which they provide mentorship and industry preparation. Referees in similar roles to recruiting managers can articulate their observations to address the alignment of the applicant to the role.',
        'question': 'Question - In this subject, are there activities that explore the applicant and referee relationship in a referee check?',
        'hint': '*The drop-down menu provides suggestions relating to the referee and job applicants could be shared, explored or viewed within the subject. Please select all responses that apply.',
        'options': ['Class discussion', '[General] Referee role outline', '[Outline] Ongoing correspondence with referees', 'Maintaining referees [information]', 'Resume assessment or development activities', 'Career portfolio', 'Other (Please specify)']
    },
    {
        'key': 'voluntary_experience3',
        'title': 'Observed Signals Indicator 3',
        'name': 'Voluntary experience(s)',
        'description': 'Indicate proactivity, passion, leadership, commitment to the industry; contributes to sustaining the social and economic wellbeing of communities; and experiences enhances systems thinking skills related to industry and operations.',
        'question': 'Question - In this subject, are voluntary experience(s) and their benefits explored?',
        'hint': '*The drop-down menu provides suggestions relating to how voluntary experience(s) could be identified, explored or viewed within the subject. Please select all responses that apply.',
        'options': ['Class discussion', 'Awareness of discipline-specific opportunities', 'Advertise opportunities', '[Inform] Benefits of voluntary opportunities', 'Industry seminars', 'Career sessions/forums', 'Other (Please specify)']
    },
    {
        'key': 'unpaid_exp_employment4',
        'title': 'Observed Signals Indicator 4',
        'name': 'Unpaid experience as a pathway to employment',
        'description': 'Experiences afford familiarity of discipline/related industry; realistic expectations gained; and development of requisite skills to demonstrate capability.',
        'question': 'Question - In this subject are pathways to employment explored from undertaking unpaid experiences?',
        'hint': '*The drop-down menu provides suggestions relating to how experiences as a pathway to employment could be identified, explored or viewed within the subject. Please select all responses that apply.',
        'options': ['Class discussion', '[Opportunities] Industry placement/projects with employment prospects', 'Alumni presentations', 'Industry profession videos [pathways]', 'Data on student employment outcomes [placement/projects]', 'Informational interviews', 'Other (Please specify)']
    },
    {
        'key': 'experience_advertisedrole5',
        'title': 'Observed Signals Indicator 5',
        'name': 'Practical experience related to an advertised role',
        'description': 'Recognise and articulate: transferable skills; relate skills and knowledge from practical experiences to an advertised position; demonstrate communication and critical thinking.',
        'question': 'Question - In this subject are practical experiences and how they relate to advertised [industry discipline] roles explored?',
        'hint': '*The drop-down menu provides suggestions relating to how practical experience and how they can relate to advertised roles could be identified, explored or viewed within the subject. Please select all responses that apply.',
        'options': ['Class discussion', 'Critical reflection tasks', 'Job description dissection', 'Writing job application tasks', 'Mock interviews', 'Preparation STAR responses', 'Placement reports', 'Other (Please specify)']
    },
    {
        'key': 'prac_exp_outcomes6',
        'title': 'Observed Signals Indicator 6',
        'name': 'Practical experience outcomes',
        'description': 'Recognise learning has occurred using thorough reflection; values the discipline workplace; confirms an interest in the industry and what it has to offer.',
        'question': 'Question - In this subject are practical experience outcomes explored?',
        'hint': '*The drop-down menu provides suggestions relating to how practical experience outcomes could be identified, shared, explored or viewed within the subject. Please select all responses that apply.',
        'options': ['Class discussion', 'Industry report on placement/project outcomes', 'Student report on placement/project outcomes', 'Employment/voluntary role gains (data)', 'Other (Please specify)']
    },
    {
        'key': 'presentation7',
        'title': 'Observed Signals Indicator 7',
        'name': 'Presentation',
        'description': 'Articulate capability through all forms of communication including written documentation; use strong verbal presentation to demonstrate intrapersonal skills; and the leadership traits required to maintain and nurture business relationships.',
        'question': 'Question - In this subject, are there opportunities for a student to present themselves as a capable industry professional?',
        'hint': '*The drop-down menu provides suggestions relating to how a student can present themselves as a capable industry professional could be identified, shared, explored or viewed within the subject. Please select all responses that apply.',
        'options': ['Class Discussion', 'Opportunities to apply skills, knowledge, attributes for assessment', 'Opportunities to apply skills, knowledge, attributes in simulated environments', 'Exposure to a range of placements/projects', 'Graduate Capabilities reflection', 'Other (Please specify)']
    },
    {
        'key': 'articulation_content8',
        'title': 'Observed Signals Indicator 8',
        'name': 'Articulation (Content)',
        'description': 'Communicate experience and connections to advertised roles; articulate working relationships; display confidence levels required to work in teams, manage tasks, and learn new workplace technologies and systems.',
        'question': 'Question - In this subject, are students provided an opportunity to articulate (communicating experiences, demonstrating working relationships and confidence) how they have completed tasks using workplace systems e.g. job design, process (methods) analysis and work measurement?',
        'hint': '*The drop-down menu provides suggestions relating to how students can articulate their practical experience could be identified, shared, explored or viewed within the subject. Please select all responses that apply.',
        'options': ['Class discussion', 'Critical thinking and application tasks', 'Case studies', 'Competency assessment tasks', 'Industry presentations', 'Build examples [application] workplace technologies and systems', 'Other (Please specify)']
    },
    {
        'key': 'leadership_attributes9',
        'title': 'Observed Signals Indicator 9',
        'name': 'Leadership attributes',
        'description': 'Forge close working relationships; display initiative and self-motivation to undertake new tasks and make decisions; complete mundane and exciting tasks and projects to exhibit leadership.',
        'question': 'Question - In this subject are leadership attributes associated with the course discipline, explored?',
        'hint': '*The drop-down menu provides suggestions relating to how leadership attributes can be identified, shared, explored or viewed within the subject. Please select all responses that apply.',
        'options': ['Class discussion', 'Exposure to workplace leader [placement/project]', 'Classroom discussion/exploration of workplace leadership', 'Guest speakers', 'Examples of leadership', 'Other (Please specify)']
    },
    {
        'key': 'self_marketing10',
        'title': 'Observed Signals Indicator 10',
        'name': 'Self-marketing',
        'description': 'Provide evidence through examples; seek organisational outcomes; demonstrate ability through writing, verbally, and in interviews; to reflect suitability to position; confirm point of difference.',
        'question': 'Question - In this subject are there opportunities for students to explore how to self-market?',
        'hint': '*The drop-down menu provides suggestions relating to how self-marketing could be identified, shared, explored or viewed within the subject. Please select all responses that apply.',
        'options': ['Class discussion', 'Personal brand activity', 'Skills strengths portfolio', 'Career portfolio', 'Job description dissection', 'Mock job applications', 'Placement applications', 'Mock job interviews', 'Career/Elevator pitch', 'Speed networking activity', 'Other (Please specify)']
    },
]

SECTION_DEFINITIONS = {
    'basic_literacy_numeracy': '"The ability to read, write, speak, listen, and perform basic mathematical procedures. Reading skills include the ability to interpret written information. Writing skills include the ability to communicate thoughts in letters and reports. Mathematical skills include the ability to solve practical problems through the use of a variety of mathematical techniques."',
    'critical_thinking': '"The ability to think creatively, make decisions, and solve problems."',
    'leadership': '"Include the ability to motivate others to achieve organisational goals. Typical characteristics of effective leadership are responsibility, self-esteem, and the ethical qualities of integrity and honesty."',
    'management': '"Includes the activities of planning, organising, leading, and controlling to meet organisational goals."',
    'interpersonal': '"Include the ability to work in teams, help others to learn, provide customer service, negotiate agreements, resolve differences, and work in a multicultural organisation."',
    'information_technology': '"Include the ability to select procedures, equipment, and tools to acquire and evaluate data."',
    'systems_thinking': '"Includes the ability to understand and operate within social, organisational, and technological systems. Designing and suggesting modifications to systems and explaining the interaction of systems in the context of the global economy are elements of systems thinking."',
    'work_ethic': '"An individual\'s disposition toward work and it includes attendance, punctuality, motivation, the ability to meet deadlines, patience, attitude, dependability, professionalism, and realistic expectations of job requirements and career advancement."',
}

EMPLOYABILITY_ITEM_TEXTS_BY_ROLE = {
    "industry": [
        "Understand and perform basic mathematic computations.",
        "Organise basic ideas; communicate orally to get their message across in discussions or a presentation.",
        "Communicate basic thoughts, ideas, and messages in writing in a clear, concise, and logical manner. If needed, they can create documents such as letters, directions, manuals, reports, graphs, and flow charts.",
        "Interpret, and respond to basic verbal messages/cues.",
        "Locate, understand and interpret basic written information in documents such as manuals, graphs, and schedules.",
        "Generate new ideas.",
        "Specify goals, generate alternatives, consider risks, and evaluate and choose the best alternative.",
        "Recognise problems and devise and implement a plan of action.",
        "Organise and process symbols, pictures, graphs, objects, and other information.",
        "Use efficient learning techniques to acquire and apply new knowledge and skills from multiple print and digital sources.",
        "Discover a rule or principle underlying the relationship between two or more objects and apply it when solving a problem.",
        "Gain additional, relevant, training/qualifications.",
        "Exert a high level of effort and persevere towards goal attainment.",
        "Believe in their own self-worth and maintain a positive view of their self.",
        "Set personal goals, monitor progress, exhibit self-control, and take responsibility for their actions.",
        "Choose ethical courses of action.",
        "Communicate ideas effectively, motivate, encourage, persuade, and convince others responsibly.",
        "Gain the support of key referees.",
        "Demonstrate commitment to the industry through voluntary experience.",
        "Select goal-relevant activities, rank them, allocate time, and prepare and follow schedules.",
        "Use or prepare budgets, make forecasts, keep records, and make adjustments to meet objectives.",
        "Acquire, store, allocate, and use materials or space efficiently.",
        "Assess employees' skills and distribute work accordingly, evaluate performance and provide feedback.",
        "Use conflict resolution skills, work in cooperation with others and contribute to group efforts.",
        "Teach other employees new skills.",
        "Interacts with clients/customers to communicate product/service benefits and satisfy customers' expectations.",
        "Work toward agreements involving exchange of resources and can resolve divergent interests.",
        "Work well with colleagues from diverse backgrounds.",
        "Demonstrate understanding, friendliness, adaptability, empathy, and politeness in group settings.",
        "Demonstrate their ability using experiences from their extra-curricular activities.",
        "Choose procedures, tools or equipment including computers and related technology.",
        "Understand overall intent and proper procedures for setup and operation of computers and computer software.",
        "Prevent, identify, or solve problems with equipment, including computers and other technology. (3)",
        "Identify the need for data, obtain data from existing sources or create it, and evaluate its relevance and accuracy.",
        "Organise, process, and maintain written or computerised records and other forms of information.",
        "Select and analyse information and communicate the results to others in oral, written, graphic, pictorial, or multimedia methods.",
        "Use computers to acquire, organise, analyse, and communicate information and demonstrate some proficiency with standard software.",
        "Know how social, organisational, and technological systems work.",
        "Distinguish trends, predict impacts of actions on system operations.",
        "Make suggestions to modify existing systems to improve products and services and develop new or alternative systems.",
        "Assess the efficient operation of social, organisational and technological systems.",
        "Recognise the efficient operation of social, organisational and technological systems.",
        "Understand the interaction and interrelationship of systems within an organisation.",
        "Understand the interaction and interrelationship of systems in a global economy.",
        "Link prior experience to deliver best practice.",
        "Know how the role contributes to the organisation.",
        "Attend required organisational meetings and events.",
        "Be on time for organisational meetings and events.",
        "Achieve organisational and personal goals independently.",
        "Complete work on-time.",
        "Understand the organisation's protocols and procedures.",
        "Demonstrate a positive attitude at work.",
        "Be dependable.",
        "Understand the benefits of experience.",
    ],
    "faculty": [],
    "students": [],
}
EMPLOYABILITY_ITEM_TEXTS_BY_ROLE["faculty"] = EMPLOYABILITY_ITEM_TEXTS_BY_ROLE["industry"][:]
EMPLOYABILITY_ITEM_TEXTS_BY_ROLE["students"] = EMPLOYABILITY_ITEM_TEXTS_BY_ROLE["industry"][:]
EMPLOYABILITY_ITEM_TEXTS_BY_ROLE["students"][13] = "Believe in your own self-worth and maintain a positive view of yourself."
EMPLOYABILITY_ITEM_TEXTS_BY_ROLE["students"][14] = "Set personal goals, monitor progress, exhibit self-control, and take responsibility for your actions."
EMPLOYABILITY_ITEM_TEXTS_BY_ROLE["students"][25] = "Interact with clients/customers to communicate product/service benefits and satisfy customers' expectations."
EMPLOYABILITY_ITEM_TEXTS_BY_ROLE["students"][26] = "Work toward agreements involving exchange of resources and resolve divergent interests."
EMPLOYABILITY_ITEM_TEXTS_BY_ROLE["students"][29] = "Demonstrate your ability using experiences from your extra-curricular activities."

SECTION_ORDER = [
    ('basic_literacy_numeracy', 'SECTION 1: Basic Literacy and Numeracy Skills', 0, 5),
    ('critical_thinking', 'SECTION 2: Critical Thinking Skills', 5, 12),
    ('leadership', 'SECTION 3: Leadership Skills', 12, 19),
    ('management', 'SECTION 4: Management Skills', 19, 23),
    ('interpersonal', 'SECTION 5: Interpersonal Skills', 23, 30),
    ('information_technology', 'SECTION 6: Information Technology Skills', 30, 37),
    ('systems_thinking', 'SECTION 7: Systems Thinking Skills', 37, 46),
    ('work_ethic', 'SECTION 8: Work Ethic', 46, 54),
]

SURVEY_CONFIGS = {
    'industry': {
        'title': 'Graduate Employability [Conceptions] Survey - Employers',
        'intro': [
            'Project Title - Determining the conceptions that faculty, employers, and students have of the knowledge, experiences, skills, and attributes of employable graduates.',
            'Background',
            'You are invited to participate in a study about the conceptions relating to the term employability. The following employability survey is part of a larger study exploring the cycle of employability learning which centralises practical experience and experiential learning as the foundation from which to transform into graduate employability. The pre-existing online employability survey exploring the eight Employability Dimensions (Rosenberg et al., 2012) is one which will assist with determining the conceptions that faculty, employers, and students have of the knowledge, experiences, skills, and attributes of employable graduates in a respective industry discipline.',
            'What is involved? As part of the analysis process, the survey results will be used to determine the conceptions that faculty, employers, and students have of the knowledge, experiences, skills, and attributes of employable graduates. As an employer, you will be asked to complete the two sections of the survey. Part I consists of Participant Information questions; Part II consists of the Employability Survey Sections (1-8). Each identify an Employability Dimension (Rosenberg et al., 2012) with corresponding question items.',
            'For further information relating to project and consent, please refer to the Participant Information Statement and Consent Form attached to the invitation email.',
            'How long will the survey take to complete? Approximately 10-15 minutes.',
            'Who can I contact if I have any questions? Lead Researcher - Dr Mary Grant, email: M.Grant@latrobe.edu.au or +61 3 9479 8888.',
        ],
        'consent_label': 'Would you like to complete the Employability Survey? (Yes - Continue; No - Opt out)',
        'demographics': [
                        {'name': 'role', 'label': 'Q1. Use 1-4 words to best describe the main function of your industry role:', 'type': 'text', 'required': True},
            {'name': 'hiring', 'label': 'Q2. Are you involved in the hiring of new employees?', 'helper': 'Hiring includes developing or contributing to job descriptions, reviewing and shortlisting applicants, interview panel participation, applicant assessment, referee checks and decision making.', 'type': 'select', 'options': ['Yes', 'No'], 'required': True},
            {'name': 'employment', 'label': 'Q3. Select the status of your employment:', 'helper': 'Part-time employee: works on average less than 38 hours per week, usually works regular hours each week, and is entitled to the same benefits as a full-time employee on a pro-rata basis. Casual employee: irregular hours are worked; sick leave and annual leave are not paid.', 'type': 'select', 'options': ['Full time', 'Part time', 'Casual', 'Contractor', 'Self-employed', 'Other'], 'required': True},
            {'name': 'age', 'label': 'Q4. Select your age range:', 'type': 'select', 'options': ['18-23','24-29','30-34','35-39','40-44','45-49','50-54','55-59','60+'], 'required': True},
            {'name': 'income', 'label': 'Q5. Select your annual range of income (AUD):', 'type': 'select', 'options': ['$0-14,000','$15-29,000','$30-44,000','$45-59,000','$60-74,000','$75-89,000','$90,000+'], 'required': True},
            {'name': 'gender', 'label': 'Q6. What is your gender?', 'type': 'select', 'options': ['Woman', 'Man', 'Non-binary', 'Other', 'Prefer not to say'], 'required': True},
            {'name': 'graduatehire', 'label': 'Q7. Does your organisation hire (or have hired in the past) graduates from courses in the same or related industry discipline?', 'type': 'select', 'options': ['Yes', 'No'], 'required': True},
        ],
        'section_prompt': '*Please indicate how important it is for recent prosthetics & orthotics graduates with 1-2 years of experience in your organisation to possess the respective knowledge, skills, and attributes (noted in the respective sections following).',
        'section_headers': {
            'basic_literacy_numeracy': 'Please indicate how important it is for recent prosthetics & orthotics graduates with 1-2 years of experience in your organisation to possess the following basic literacy and numeracy skills. Having an ability to:',
            'critical_thinking': 'Please indicate how important it is for recent prosthetics & orthotics graduates with 1-2 years of experience in your organisation to possess the following critical thinking skills. Having an ability to:',
            'leadership': 'Please indicate how important it is for recent prosthetics & orthotics graduates with 1-2 years of experience in your organisation to possess the following leadership skills. Having an ability to:',
            'management': 'Please indicate how important it is for recent prosthetics & orthotics graduates with 1-2 years of experience in your organisation to possess the following management skills. Having an ability to:',
            'interpersonal': 'Please indicate how important it is for recent prosthetics & orthotics graduates with 1-2 years of experience in your organisation to possess the following interpersonal skills. Having an ability to:',
            'information_technology': 'Please indicate how important it is for recent prosthetics & orthotics graduates with 1-2 years of experience in your organisation to possess the following information technology skills. Having an ability to:',
            'systems_thinking': 'Please indicate how important it is for recent prosthetics & orthotics graduates with 1-2 years of experience in your organisation to possess the following systems thinking skills. Having an ability to:',
            'work_ethic': 'Please indicate how important it is for recent prosthetics & orthotics graduates with 1-2 years of experience in your organisation to possess the following work ethic attributes. Having an ability to:',
        },
        'course_label': 'Course Name', 'thanks': 'Thank you for taking the time to complete this survey. Your response has been recorded. Please contact Dr Mary Grant, Lead Researcher: M.Grant@latrobe.edu.au or +61 3 9479 8888 should you have any queries or concerns.'
    },
    'faculty': {
        'title': 'Graduate Employability [Conceptions] Survey - Faculty',
        'intro': [
            'Project Title - Determining the conceptions that faculty, employers, and students have of the knowledge, experiences, skills, and attributes of employable graduates.',
            'Background',
            'You are invited to participate in a study about the conceptions relating to the term employability. The following employability survey is part of a larger study exploring the cycle of employability learning which centralises practical experience and experiential learning as the foundation from which to transform into graduate employability. The pre-existing online employability survey exploring the eight Employability Dimensions (Rosenberg et al., 2012) is one which will assist with determining the conceptions that faculty, employers, and students have of the knowledge, experiences, skills, and attributes of employable graduates in a respective industry discipline.',
            'What is involved? As part of the analysis process, the survey results will be used to determine the conceptions that faculty, employers, and students have of the knowledge, experiences, skills, and attributes of employable graduates. As a staff of faculty, you will be asked to complete the two sections of the survey. Part I consists of Participant Information questions; Part II consists of the Employability Survey Sections (1-8). Each identify an Employability Dimension (Rosenberg et al., 2012) with corresponding question items.',
            'For further information relating to project and consent, please refer to the Participant Information Statement and Consent Form attached to the invitation email.',
            'How long will the survey take to complete? Approximately 10-15 minutes.',
            'Who can I contact if I have any questions? Lead Researcher - Dr Mary Grant, email: M.Grant@latrobe.edu.au or +61 3 9479 8888.',
        ],
        'consent_label': 'Would you like to complete the Employability Survey? (Yes - Continue; No - Opt out)',
        'demographics': [
                        {'name': 'role', 'label': 'Q1. Use 2-4 words to best describe the main function of your role:', 'type': 'text', 'required': True},
            {'name': 'employment', 'label': 'Q2. Select the status of your employment:', 'helper': 'Part-time employee: works on average less than 38 hours per week, usually works regular hours each week, and is entitled to the same benefits as a full-time employee on a pro-rata basis. Casual employee: irregular hours are worked; sick leave and annual leave are not paid.', 'type': 'select', 'options': ['Full time', 'Part time', 'Casual', 'Other'], 'required': True},
            {'name': 'age', 'label': 'Q3. Select your age range:', 'type': 'select', 'options': ['18-23','24-29','30-34','35-39','40-44','45-49','50-54','55-59','60+'], 'required': True},
            {'name': 'gender', 'label': 'Q4. What is your gender:', 'type': 'select', 'options': ['Woman', 'Man', 'Non-binary', 'Other', 'Prefer not to say'], 'required': True},
        ],
        'section_prompt': '*Please indicate how important it is for your recent graduates to possess the respective knowledge, skills, and attributes (noted in the respective sections to follow) in a prosthetics and orthotics role within an organisation.',
        'section_headers': {
            'basic_literacy_numeracy': 'How important is it to for your course graduates to possess basic literacy and numeracy skills in a prosthetics and orthotics graduate role within an organisation? Having an ability to:',
            'critical_thinking': 'How important is it for your graduates to possess critical thinking skills in a prosthetics and orthotics graduate role within an organisation? Having an ability to:',
            'leadership': 'How important is it for your graduates to possess leadership skills in a prosthetics and orthotics graduate role within an organisation? Having an ability to:',
            'management': 'How important is it for your graduates to possess management skills in a prosthetics and orthotics graduate role within an organisation? Having an ability to:',
            'interpersonal': 'How important is it for your graduates to possess interpersonal skills in a prosthetics and orthotics graduate role within an organisation? Having an ability to:',
            'information_technology': 'How important is it for your graduates to possess information technology skills in a prosthetics and orthotics graduate role within an organisation? Having an ability to:',
            'systems_thinking': 'How important is it for your graduates to possess systems thinking skills in a prosthetics and orthotics graduate role within an organisation? Having an ability to:',
            'work_ethic': 'How important is it for your graduates to possess work ethic skills in a prosthetics and orthotics graduate role within an organisation? Having an ability to:',
        },
        'course_label': 'Course Name', 'thanks': 'Thank you for taking the time to complete this survey. Your response has been recorded. Please contact Dr Mary Grant, Lead Researcher: M.Grant@latrobe.edu.au or +61 3 9479 8888 should you have any queries or concerns.'
    },
    'students': {
        'title': 'Graduate Employability [Conceptions] Survey - Students',
        'intro': [
            'Project Title - Determining the conceptions that faculty, employers, and students have of the knowledge, experiences, skills, and attributes of employable graduates.',
            'Background',
            'The following employability survey is part of a larger study exploring the cycle of employability learning which centralises practical experience and experiential learning as the foundation from which to transform into graduate employability. The pre-existing online employability survey exploring the eight Employability Dimensions (Rosenberg et al., 2012) is one which will assist with determining the conceptions that faculty, employers, and students have of the knowledge, experiences, skills, and attributes of employable graduates in a respective industry discipline.',
            'What is involved? As part of the analysis process, the survey results will be used to determine the conceptions that faculty, employers, and students have of the knowledge, experiences, skills, and attributes of employable graduates. As a pre-qualified student, you will be asked to complete the two sections of the survey. Part I consists of Participant Information questions; Part II consists of the Employability Survey Sections (1-8). Each identify an Employability Dimension (Rosenberg et al., 2012) with corresponding question items.',
            'For further information relating to project and consent, please refer to the Participant Information Statement and Consent Form attached to the invitation email.',
            'How long will the survey take to complete? Approximately 10-15 minutes.',
            'Who can I contact if I have any questions? Lead Researcher - Dr Mary Grant, email: M.Grant@latrobe.edu.au or +61 3 9479 8888.',
        ],
        'consent_label': 'Would you like to complete the Employability Survey? (Yes - Continue; No - Opt out)',
        'demographics': [
                        {'name': 'employment', 'label': 'Q1. Select the status of your study:', 'type': 'select', 'options': ['Full time', 'Part time', 'Other'], 'required': True},
            {'name': 'age', 'label': 'Q2. Select your age range:', 'type': 'select', 'options': ['18-23','24-29','30-34','35-39','40-44','45-49','50-54','55-59','60+'], 'required': True},
            {'name': 'gender', 'label': 'Q3. What is your gender:', 'type': 'select', 'options': ['Woman', 'Man', 'Non-binary', 'Other', 'Prefer not to say'], 'required': True},
        ],
        'section_prompt': '*Please indicate how important it is to possess the respective knowledge, skills, and attributes (noted in the respective sections to follow) in a prosthetics or orthotics-related role within an organisation.',
        'section_headers': {
            'basic_literacy_numeracy': 'How important is it to possess basic literacy and numeracy skills in a prosthetics and orthotics graduate role within an organisation? Having an ability to:',
            'critical_thinking': 'How important it is to possess critical thinking skills in a prosthetics and orthotics graduate role within an organisation? Having an ability to:',
            'leadership': 'How important is it to possess leadership skills in a prosthetics and orthotics graduate role within an organisation? Having an ability to:',
            'management': 'How important is it to possess management skills in a prosthetics and orthotics graduate role within an organisation? Having an ability to:',
            'interpersonal': 'How important is it to possess interpersonal skills in a prosthetics and orthotics graduate role within an organisation? Having an ability to:',
            'information_technology': 'How important is it to possess information technology skills in a prosthetics and orthotics graduate role within an organisation? Having an ability to:',
            'systems_thinking': 'How important is it to possess systems thinking skills in a prosthetics and orthotics graduate role within an organisation? Having an ability to:',
            'work_ethic': 'How important is it to possess work ethic skills in a prosthetics and orthotics graduate role within an organisation? Having an ability to:',
        },
        'course_label': 'Course Name', 'thanks': 'Thank you for taking the time to complete this survey. Your response has been recorded. Please contact Dr Mary Grant, Lead Researcher: M.Grant@latrobe.edu.au or +61 3 9479 8888 should you have any queries or concerns.'
    },
}

STUDENT_CHECKLIST_INTRO = """The purpose of the following Student Mapping Survey & Employability Signals Checklist is to benchmark the experiences of students within a course discipline against evidence-based research. The sections of this survey outline the importance of Preparation, Practice and Presentation to develop graduate employability.

The mapping survey is divided into four mapping templates:
1. Preparation – Industry Awareness factors
2. Preparation – Self-Awareness factors
3. Practice – Practical Experiences
4. Performance – Observed Signal indicators/Outcomes

The mapping survey seeks to recognise and capture course discipline activity, through study and practical experiences that contribute to developing student employability, no matter how small. In doing so, the aim is to recognise the extent of this activity that is implemented in subjects at all year levels of a course discipline."""



def studentise(question: str) -> str:
    return (question.replace('In this subject', 'In any of your course subjects')
                   .replace('students', 'you')
                   .replace('student', 'you')
                   .replace('their', 'your'))
