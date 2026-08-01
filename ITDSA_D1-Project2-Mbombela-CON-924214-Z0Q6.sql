--1.1.
CREATE TABLE INSTRUCTOR (
    instructorID NUMBER(5) PRIMARY KEY,
    instructorName VARCHAR2(50) NOT NULL
);
CREATE TABLE MODULE (
    moduleCode VARCHAR2(10) PRIMARY KEY,
    moduleName VARCHAR2(50) NOT NULL,
    instructorID NUMBER(5) NOT NULL,
    CONSTRAINT fk_module_instructor
        FOREIGN KEY (instructorID)
        REFERENCES INSTRUCTOR(instructorID)
);
CREATE TABLE STUDENT (
    studentNo NUMBER(10) PRIMARY KEY,
    studentName VARCHAR2(50) NOT NULL
);
CREATE TABLE REGISTRATION (
    moduleCode VARCHAR2(10),
    studentNo NUMBER(10),

    CONSTRAINT pk_registration
        PRIMARY KEY (moduleCode, studentNo),

    CONSTRAINT fk_registration_module
        FOREIGN KEY (moduleCode)
        REFERENCES MODULE(moduleCode),

    CONSTRAINT fk_registration_student
        FOREIGN KEY (studentNo)
        REFERENCES STUDENT(studentNo)
);

--1.2.
CREATE SEQUENCE instructor_seq
START WITH 1
INCREMENT BY 1
NOCACHE
NOCYCLE;

CREATE SEQUENCE student_seq
START WITH 1001
INCREMENT BY 1
NOCACHE
NOCYCLE;

--1.3.
INSERT INTO INSTRUCTOR
VALUES (
    instructor_seq.NEXTVAL,
    'Siyabonga Khoza'
);

INSERT INTO INSTRUCTOR
VALUES (
    instructor_seq.NEXTVAL,
    'Nothando Mbungela'
);

INSERT INTO MODULE
VALUES ('DAT101',
        'Database Systems',
        1);

INSERT INTO MODULE
VALUES ('PRG201',
        'Programming Fundamentals',
        1);
INSERT INTO STUDENT
VALUES (student_seq.NEXTVAL,
        'Abdul Sunday');

INSERT INTO STUDENT
VALUES (student_seq.NEXTVAL,
        'Samuel George');

INSERT INTO REGISTRATION
VALUES ('DAT101', 1001);

INSERT INTO REGISTRATION
VALUES ('PRG201', 1002);
COMMIT;

--1.4.
CREATE OR REPLACE VIEW vw_instructor_modules AS
SELECT
    i.instructorName,
    m.moduleName
FROM INSTRUCTOR i
INNER JOIN MODULE m
    ON i.instructorID = m.instructorID;

--1.5. 
CREATE OR REPLACE PROCEDURE register_student_module (
    p_studentNo  IN STUDENT.studentNo%TYPE,
    p_moduleCode IN MODULE.moduleCode%TYPE
)
AS
    v_count NUMBER;
BEGIN

    SELECT COUNT(*)
    INTO v_count
    FROM REGISTRATION
    WHERE studentNo = p_studentNo
      AND moduleCode = p_moduleCode;

    IF v_count = 0 THEN

        INSERT INTO REGISTRATION
        VALUES (p_moduleCode, p_studentNo);

        DBMS_OUTPUT.PUT_LINE
        ('Student registered successfully.');

    ELSE

        DBMS_OUTPUT.PUT_LINE
        ('Student already registered for this module.');

    END IF;

END;
/